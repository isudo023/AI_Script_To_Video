
from pathlib import Path
import random

from PIL import Image, ImageDraw, ImageFilter


class VisualGenerator:

    def __init__(self):
        self.width = 1920
        self.height = 1080

        self.output_dir = Path("output/images")
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Funky and vibrant colour palettes.
        self.palettes = [
            [(255, 70, 120), (255, 190, 60), (50, 220, 200)],
            [(50, 150, 255), (180, 70, 255), (255, 100, 170)],
            [(255, 100, 50), (255, 220, 70), (80, 210, 130)],
            [(30, 200, 190), (100, 120, 255), (255, 100, 180)],
            [(255, 80, 150), (140, 230, 90), (255, 170, 50)]
        ]

    def create_background(self, colors):

        image = Image.new(
            "RGB",
            (self.width, self.height)
        )

        draw = ImageDraw.Draw(image)

        # Create a colourful horizontal gradient.
        for y in range(self.height):

            for x in range(0, self.width, 4):

                ratio = x / self.width

                color = tuple(
                    int(
                        colors[0][i] * (1 - ratio)
                        + colors[1][i] * ratio
                    )
                    for i in range(3)
                )

                draw.rectangle(
                    (x, y, x + 3, y),
                    fill=color
                )

        # Add colourful glowing shapes.
        glow = Image.new(
            "RGBA",
            (self.width, self.height),
            (0, 0, 0, 0)
        )

        glow_draw = ImageDraw.Draw(glow)

        glow_draw.ellipse(
            (500, 100, 1500, 1000),
            fill=(*colors[2], 120)
        )

        glow = glow.filter(
            ImageFilter.GaussianBlur(160)
        )

        image = Image.alpha_composite(
            image.convert("RGBA"),
            glow
        )

        # Add funky abstract circles.
        shapes = Image.new(
            "RGBA",
            (self.width, self.height),
            (0, 0, 0, 0)
        )

        shape_draw = ImageDraw.Draw(shapes)

        for _ in range(40):

            x = random.randint(0, self.width)
            y = random.randint(0, self.height)
            radius = random.randint(30, 120)

            color = random.choice(colors)

            shape_draw.ellipse(
                (
                    x - radius,
                    y - radius,
                    x + radius,
                    y + radius
                ),
                fill=(*color, 65)
            )

        # Add small decorative particles.
        for _ in range(180):

            x = random.randint(0, self.width)
            y = random.randint(0, self.height)
            radius = random.randint(2, 6)

            shape_draw.ellipse(
                (
                    x - radius,
                    y - radius,
                    x + radius,
                    y + radius
                ),
                fill=(255, 255, 255, 170)
            )

        image = Image.alpha_composite(
            image,
            shapes
        )

        return image.convert("RGB")

    def generate_visual(self, title=None, filename="section_1.jpg"):
        """
        Generate one colourful background.
        The title argument is retained for compatibility,
        but no text is ever drawn on the image.
        """

        index = len(list(self.output_dir.glob("section_*.jpg")))
        colors = self.palettes[index % len(self.palettes)]

        image = self.create_background(colors)

        output_path = self.output_dir / filename

        image.save(
            output_path,
            quality=95
        )

        print(f"Visual generated: {output_path}")

        return str(output_path)

    def generate_visuals(self, number_of_images=5):

        generated_images = []

        for index in range(number_of_images):

            colors = self.palettes[
                index % len(self.palettes)
            ]

            image = self.create_background(colors)

            output_path = (
                self.output_dir /
                f"section_{index + 1}.jpg"
            )

            image.save(
                output_path,
                quality=95
            )

            generated_images.append(str(output_path))

            print(f"Visual generated: {output_path}")

        print(
            f"\nTotal visuals generated: {len(generated_images)}"
        )

        return generated_images

    def generate_visuals_for_sections(self, sections):
        """
        Generate one text-free background for every script section.
        """

        return self.generate_visuals(len(sections))


if __name__ == "__main__":

    generator = VisualGenerator()

    images = generator.generate_visuals(5)

    print("\nFUNKY BACKGROUNDS GENERATED SUCCESSFULLY!")
    print(f"Total visuals generated: {len(images)}")
