def main():
    name = input("File name:")
    print(media_type(name))


def media_type(name):
    name = name.strip().lower()
    if name.endswith(".gif"):
        return "image/gif"
    elif name.endswith((".jpg", ".jpeg")):
        return "image/jpeg"
    elif name.endswith(".png"):
        return "image/png"
    elif name.endswith(".pdf"):
        return "application/pdf"
    elif name.endswith(".txt"):
        return "text/plain"
    elif name.endswith(".zip"):
        return "application/zip"
    else:
        return "application/octet-stream"


if __name__ == "__main__":
    main()
