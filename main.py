import config


def show_menu():
    print("\n--- Customer Feedback and Complaint Analyzer ---")
    print("1. Setup sample reviews file")
    print("2. View all reviews")
    print("3. Add a new review")
    print("4. Save report and chart")
    print("5. Exit")


def view_reviews(reviews):
    if len(reviews) == 0:
        print("No Review Available")
        return

    print("\nTotal reviews:", len(reviews))
    for rid, text in reviews:
        print(rid + ": " + text)


def main():
    while True:
        show_menu()
        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            config.setup_reviews_file()
            print("Sample reviews file setup complete.")
        elif choice == "2":
            reviews = config.read_reviews()
            view_reviews(reviews)
        elif choice == "3":
            review_id = input("Enter review ID (e.g. R27): ").strip()
            text = input("Enter review text: ").strip()
            if review_id == "" or text == "":
                print("Review ID and text cannot be empty.")
            else:
                config.add_review_to_file(review_id, text)
                print("Review added.")
        elif choice == "4":
            reviews = config.read_reviews()
            config.save_report_and_charts(reviews)
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1 to 5.")


main()