from transformers import pipeline


class ImageCaptioning:

    def __init__(self):

        self.model = pipeline(
            "image-to-text",
            model="Salesforce/blip-image-captioning-base"
        )

    def generate_caption(
        self,
        image_path
    ):

        result = self.model(
            image_path
        )

        return result[0][
            "generated_text"
        ]