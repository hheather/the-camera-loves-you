from openai import OpenAI
import os
import oss2


class QwenClient():
    ACCESS_KEY_ID = "xxx"
    ACCESS_KEY_SECRET = "xxx"
    
    def __init__(self):
        self.client = OpenAI(
            # If the environment variable is not configured, replace the following line with: api_key="sk-xxx"
            api_key='sk-XXX',
            base_url="https://dashscope-intl.aliyuncs.com/compatible-mode/v1",
        )

        # OSS setup
        self.oss_region = "oss-eu-west-1"
        self.bucket_name = "heather-thesis-images"

        auth = oss2.Auth(self.ACCESS_KEY_ID, self.ACCESS_KEY_SECRET)
        self.bucket = oss2.Bucket(auth, f"https://{self.oss_region}.aliyuncs.com", self.bucket_name)

    def upload_and_get_url(self, local_path, expire_seconds=120):
        """
        Uploads image to OSS and returns a temporary signed URL.
        """
        filename = os.path.basename(local_path)

        # Upload original file
        self.bucket.put_object_from_file(filename, local_path)

        # Generate signed URL (private bucket)
        signed_url = self.bucket.sign_url("GET", filename, expire_seconds)
        return signed_url

    def describe(self, image_path):
        # 1. Upload to OSS
        signed_url = self.upload_and_get_url(image_path)

        # 2. Call Qwen with correct Vision API schema
        completion = self.client.chat.completions.create(
            model="qwen2.5-vl-3b-instruct",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {"url": signed_url},
                        },
                        {
                            "type": "text",
                            "text": (
                                "Describe ONLY the person in the image. "
                                "Ignore the background completely. "
                                "Mention: facial expression, hair colour/type, outfit, pose, and any notable visible features. "
                                "Be objective and only describe what is clearly visible."
                            ),
                        },
                    ],
                }
            ],
            stream=True,
        )

        # 3. Stream output
        full_content = ""
        for chunk in completion:
            delta = chunk.choices[0].delta
            if delta.content:
                full_content += delta.content
        # print(full_content)
        return full_content
