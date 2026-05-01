import cv2

def save_image(image):
    print("Enter file name to save")
    file_name = input("Enter file name (.jpg): ") + ".jpg"
    cv2.imwrite(file_name , image)
    print("Image saved successfully")

def show_image(image):
    cv2.imshow("image" , image)
    cv2.waitKey()
    cv2.destroyAllWindows()
    print("\n ============= ============")

def save_or_show(image):
    save_or_show = input(
            "\nIf you want to \n1. save the image \n2. show the image \n(enter the number) \n:"
        )
    if save_or_show == "1":
        save_image(image)
    elif save_or_show == "2":
        show_image(image)
    else:
        print("Enter valid option \nYou baster !")
        print("\n ============= ============")


print("Enter image location")
Image = input(":")
if Image is not None:
    image = cv2.imread(Image)

    mode = input(
        "\nWhat you want to do ? \n1. Draw a line \n2. Draw a rectangle \n3. Draw a circle \n4. Add any text \n(enter number only) \n:"
        )

    if mode == "1":
        print("You have tell some things !")
        print(" ============= ============")
        print("\nEnter line's starting and ending point -->")
        pt1_line = tuple(map(int, input("Enter 1st point \n(x , y): ").split()))
        pt2_line = tuple(map(int, input("Enter 2nd point \n(x , y): ").split()))
        color_line = tuple(map(int, input("\nEnter color (B G R): ").split()))
        thickness_line = int(input("\nEnter the thickness of line \n:"))
        lined_image = cv2.line(image , pt1_line , pt2_line , color_line , thickness_line)

        save_or_show(lined_image)

    elif mode == "2":
        print("You have tell some things !")
        print("============= ============")
        print("\nEnter rectangles 1st and 4th corner point -->")
        pt1_rec = tuple(map(int, input("Enter 1st point \n(x , y): ").split()))
        pt2_rec = tuple(map(int, input("Enter 2nd point \n(x , y): ").split()))
        color_rec = tuple(map(int, input("\nEnter color (B G R): ").split()))
        thickness_rec = int(input("\nEnter the thickness of rectangle \nNormal Thickness : 1 , 2, 3, 4, .... \nAll Filled : -1 \n:"))
        rec_image = cv2.rectangle(image , pt1_rec , pt2_rec , color_rec , thickness_rec)

        save_or_show(rec_image)

    elif mode == "3":
        print("You have tell some things !")
        print(" ============= ============")
        center_cir = tuple(map(int ,input("\nEnter the center point \n(x , y) : ").split()))
        radius = int(input("Enter the radius for circle \n:"))
        color_cir = tuple(map(int, input("\nEnter color (B G R): ").split()))
        thickness_cir = int(input("\nEnter the thickness of rectangle \nNormal Thickness : 1 , 2, 3, 4, .... \nAll Filled : -1 \n:"))

        cir_img = cv2.circle(image , center_cir , radius ,color_cir ,  thickness_cir)

        save_or_show(cir_img)

    elif mode == "4":
        print("You have tell some things !  \n(you choose text their are such things i will ask ☠️)")
        print("\n ============= ============")

        text = input("\nEnter your text \n:")
        org = tuple(map(int , input("Enter position \n(x , y) :").split()))
        font_size = float(input("Enter Font size \n(In between 1.0 to 2.0) \n:"))
        color_text = tuple(map(int, input("\nEnter color (B G R): ").split()))
        thickness_text = int(input("\nEnter the thickness of rectangle \nNormal Thickness : 1 , 2, 3, 4, .... \nAll Filled : -1 \n:"))
        text_image = cv2.putText(image , text , org , cv2.FONT_HERSHEY_COMPLEX , font_size , color_text , thickness_text)

        save_or_show(text_image)

    else:
        print("Enter valid option")

else:
    print("Image Not found")






