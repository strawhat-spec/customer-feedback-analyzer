import csv
import numpy as np
import matplotlib.pyplot as plt

group_no = 16
min_reviews = 10 + group_no  # 26

reviews_file = "reviews.csv"
report_file = "feedback_report.txt"

keywords = [
    "slow", "delay", "failed", "error", "blocked",
    "fee", "charged", "support", "app", "crash"
]

# Built-in sample reviews 
builtin_reviews = [
    ("R01", "Good service! Slow payment."),
    ("R02", "App crash during transfer."),
    ("R03", "Hidden fee charged on card."),
    ("R04", "Fast login and helpful support."),
    ("R05", "Slow payment settlement today."),
    ("R06", "Card blocked without warning!"),
    ("R07", "Transfer failed with error code."),
    ("R08", "Customer support took too long."),
    ("R09", "Great app experience overall."),
    ("R10", "Delay in international wire."),
    ("R11", "Fee charged twice on statement."),
    ("R12", "App crash after update."),
    ("R13", "Slow support response on chat."),
    ("R14", "Payment failed at checkout."),
    ("R15", "Smooth savings account setup."),
    ("R16", "Error while paying utility bill."),
    ("R17", "Account blocked for hours."),
    ("R18", "Extra fee charged unexpectedly."),
    ("R19", "Slow app loading on mobile."),
    ("R20", "Helpful agent solved my issue."),
    ("R21", "Delay in OTP delivery."),
    ("R22", "App crash when opening loans."),
    ("R23", "Support closed my ticket early."),
    ("R24", "Failed card swipe at store."),
    ("R25", "Good interface, minor delay."),
    ("R26", "Unfair fee charged on transfer."),
]


def setup_reviews_file():
    f = open(reviews_file, "w", newline="")
    writer = csv.writer(f)
    writer.writerow(["review_id", "text"])
    for item in builtin_reviews:
        writer.writerow([item[0], item[1]])
    f.close()


def read_reviews():
    reviews = []
    f = open(reviews_file, "r", newline="")
    reader = csv.DictReader(f)
    for row in reader:
        reviews.append((row["review_id"], row["text"]))
    f.close()
    return reviews


def add_review_to_file(review_id, text):
    f = open(reviews_file, "a", newline="")
    writer = csv.writer(f)
    writer.writerow([review_id, text])
    f.close()

def save_report_and_charts(reviews):
    if len(reviews) == 0:
        print("No Review Available")
        return

    lengths = []
    for ref, text in reviews:
        lengths.append(len(text.split()))

    avg_words = np.mean(np.array(lengths))

    f = open(report_file, "w")
    f.write("Total reviews: " + str(len(reviews)) + "\n")
    f.write("Average words: " + str(round(float(avg_words), 2)) + "\n")
    f.close()

    x_vals = []
    i = 1
    for _ in lengths:
        x_vals.append(i)
        i = i + 1

    plt.plot(x_vals, lengths, marker="o")
    plt.title("Review Lengths")
    plt.xlabel("Review")
    plt.ylabel("Word Count")
    plt.savefig("line_chart.png")
    plt.close()

    print("Report and Chart Saved Successfully")