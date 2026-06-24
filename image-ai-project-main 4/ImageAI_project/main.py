from image_utils import *
from ai_filters import *

def main():
    print("=== Image Processing Tool ===")

    path = input("Enter image path (example: images/nature.jpg): ")
    img = load_image(path)

    if img is None:
        return

    while True:
        print("\nChoose Operation:")
        print("1. Resize")
        print("2. Grayscale")
        print("3. Blur")
        print("4. Edge Detection")
        print("5. Cartoon Effect")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            scale = int(input("Enter resize percentage: "))
            output = resize_image(img, scale)
            save_image("output/resized.png", output)

        elif choice == "2":
            output = convert_to_gray(img)
            save_image("output/gray.png", output)

        elif choice == "3":
            output = blur_image(img)
            save_image("output/blur.png", output)

        elif choice == "4":
            output = edge_detection(img)
            save_image("output/edges.png", output)

        elif choice == "5":
            output = cartoon_effect(img)
            save_image("output/cartoon.png", output)

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Invalid choice")
            continue

        print("✅ Output saved in output folder!")


if __name__ == "__main__":
    main()