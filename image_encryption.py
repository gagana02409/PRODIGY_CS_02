
from PIL import Image
from tkinter import Tk, filedialog


def process_image(input_path, output_path, key):
    try:
        # Open the image
        image = Image.open(input_path).convert("RGBA")

        # Get all pixels from the image
        pixels = list(image.get_flattened_data())

        # Store modified pixels
        new_pixels = []

        # Apply XOR operation to each RGB pixel
        for r, g, b, a in pixels:
            new_r = r ^ key
            new_g = g ^ key
            new_b = b ^ key

            new_pixels.append((new_r, new_g, new_b, a))

        # Update image pixels
        image.putdata(new_pixels)

        # Save the processed image
        image.save(output_path)

        print(f"\nImage saved successfully: {output_path}")

    except FileNotFoundError:
        print("Error: Image file not found!")

    except Exception as e:
        print("An error occurred:", e)


if __name__ == "__main__":

    print("\n===== IMAGE ENCRYPTION TOOL =====")
    print("1. Encrypt Image")
    print("2. Decrypt Image")

    choice = input("\nEnter your choice (1 or 2): ").strip()

    if choice not in ["1", "2"]:
        print("Invalid choice! Please enter 1 or 2.")

    else:
        # Open image selection window
        root = Tk()
        root.withdraw()

        input_path = filedialog.askopenfilename(
            title="Select an image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("All files", "*.*")
            ]
        )

        root.destroy()

        if not input_path:
            print("No image selected. Exiting program.")

        else:
            # Select output location
            root = Tk()
            root.withdraw()

            output_path = filedialog.asksaveasfilename(
                title="Save processed image",
                defaultextension=".png",
                filetypes=[
                       ("PNG files", "*.png")
                ]
            )

            root.destroy()

            if not output_path:
                print("No output location selected. Exiting program.")

            else:
                try:
                    key = int(input("Enter encryption key (0-255): "))

                    if key < 0 or key > 255:
                        print("Error: Key must be between 0 and 255.")

                    else:
                        process_image(input_path, output_path, key)

                        if choice == "1":
                            print("\nImage encryption completed!")

                        else:
                            print("\nImage decryption completed!")

                except ValueError:
                    print("Invalid key! Please enter a number.")
