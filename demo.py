from storyboard import Shot, build


def describe(clip):
    shot = clip.shot
    mode = "首尾帧" if shot.end_image else "单图"
    return f"{shot.name} [{clip.start}, {clip.stop}) {mode} · {shot.action}"


if __name__ == "__main__":
    cards = [
        Shot("A", 48, "纸船离岸", "shore.png", "pool.png"),
        Shot("B", 24, "镜头拉远", "pool.png"),
    ]
    print(*build(cards, describe), sep="\n")
