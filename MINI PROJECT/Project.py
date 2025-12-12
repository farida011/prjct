# -*- coding: utf-8 -*-

class User:
    def __init__(self, name, is_moderator=False):
        self.name = name
        self.is_moderator = is_moderator

    def __str__(self):
        return self.name


class Post:
    def __init__(self, text, author):
        self.text = text
        self.author = author

    def __str__(self):
        return f"{self.author.name}: {self.text}"


class Topic:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.posts = []
        self.closed = False

    def add_post(self, post):
        if not self.closed:
            self.posts.append(post)
        else:
            print("Topic is closed.")

    def __str__(self):
        status = "Closed" if self.closed else "Open"
        return f"{self.title} ({status}), author: {self.author.name}"


class Forum:
    def __init__(self):
        self.topics = []

    def create_topic(self, title, user):
        topic = Topic(title, user)
        self.topics.append(topic)
        return topic

    def delete_post(self, topic, index, user):
        if user.is_moderator:
            if 0 <= index < len(topic.posts):
                topic.posts.pop(index)
                print("Post deleted.")
            else:
                print("Invalid post number.")
        else:
            print("Moderator permissions required.")

    def close_topic(self, topic, user):
        if user.is_moderator:
            topic.closed = True
            print("Topic closed.")
        else:
            print("Moderator permissions required.")


def main():
    forum = Forum()

    users = {
        "1": User("Alice"),
        "2": User("Bob"),
        "3": User("Eve", is_moderator=True)
    }

    while True:
        print("\n=== FORUM MENU ===")
        print("1. Create topic")
        print("2. Show topics")
        print("3. Add post")
        print("4. Show posts")
        print("5. Delete post (moderator)")
        print("6. Close topic (moderator)")
        print("0. Exit")

        choice = input("Choose: ")

        if choice == "0":
            break

        elif choice == "1":
            user = users[input("Choose user (1-Alice, 2-Bob, 3-Eve): ")]
            title = input("Topic title: ")
            t = forum.create_topic(title, user)
            print("Topic created:", t)

        elif choice == "2":
            for i, t in enumerate(forum.topics):
                print(f"{i}. {t}")

        elif choice == "3":
            if not forum.topics:
                print("No topics yet.")
                continue
            idx = int(input("Topic number: "))
            if 0 <= idx < len(forum.topics):
                topic = forum.topics[idx]
                user = users[input("User (1,2,3): ")]
                text = input("Post text: ")
                topic.add_post(Post(text, user))
            else:
                print("Invalid topic.")

        elif choice == "4":
            if not forum.topics:
                print("No topics yet.")
                continue
            idx = int(input("Topic number: "))
            if 0 <= idx < len(forum.topics):
                for i, p in enumerate(forum.topics[idx].posts):
                    print(f"{i}. {p}")
            else:
                print("Invalid topic.")

        elif choice == "5":
            user = users[input("User (must be moderator): ")]
            if not user.is_moderator:
                print("Not a moderator.")
                continue
            idx = int(input("Topic number: "))
            if 0 <= idx < len(forum.topics):
                topic = forum.topics[idx]
                postnr = int(input("Post number: "))
                forum.delete_post(topic, postnr, user)
            else:
                print("Invalid topic.")

        elif choice == "6":
            user = users[input("User (must be moderator): ")]
            if not user.is_moderator:
                print("Not a moderator.")
                continue
            idx = int(input("Topic number: "))
            if 0 <= idx < len(forum.topics):
                forum.close_topic(forum.topics[idx], user)
            else:
                print("Invalid topic.")


if __name__ == "__main__":
    main()
