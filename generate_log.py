from lib.generate_log import fetch_data, generate_log


def main():
    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)

    log_data = [
        "User logged in",
        "User updated profile",
        f"Fetched post: {title}",
    ]
    generate_log(log_data)


if __name__ == "__main__":
    main()