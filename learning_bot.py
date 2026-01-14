import praw

def main():
    # This is a simple script to learn how to authenticate with Reddit
    # and read the top posts from r/test.
    reddit = praw.Reddit(
        client_id="YOUR_ID",
        client_secret="YOUR_SECRET",
        user_agent="python:learning_api:v1.0",
        username="MyUsername",
        password="MyPassword"
    )

    print(f"Logged in as: {reddit.user.me()}")

    # Read top 5 posts from r/test to verify connection
    for submission in reddit.subreddit("test").hot(limit=5):
        print(submission.title)

if __name__ == "__main__":
    main()
