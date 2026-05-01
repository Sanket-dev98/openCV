import cv2

img_loc = input("Enter image location : ")
if img_loc is not None:
    image = cv2.imread(img_loc)
    print("Image read successfully")

    save_or_show = input(f"Do you want save or show: \nFor save type save\nFor show type show\n: ")
    save_or_show_c = save_or_show.lower()
    if save_or_show_c == "save":
        print("Enter file name to save")
        file_name = input(":")
        cv2.imwrite(file_name , image)
        print("Image saved successfully")

    elif save_or_show_c == "show":
        opinion = input("If you want i can convert into gray yes or no : ")
        opinion_c = opinion.lowercase()
        if opinion_c == "yes":
            gray = cv2.cvtColor(image , cv2.COLOR_BGR2GRAY)
            cv2.imshow("Gray image" , gray)
            cv2.waitKey(0)
            cv2.destroyAllWindows()

        elif opinion_c == "no":
            cv2.imshow("Gray image" , image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()

        else:
            print("Opinion is not satisfied")

    else:
        print("🙄")

else:
    print("Image not found 😑")
