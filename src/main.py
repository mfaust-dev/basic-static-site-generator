import os
import shutil


def copy_contents(src: str, dst: str) -> None:
    # Are we at the root of the src path?
    if len(src.split("/", 2)) == 2:
        if os.path.exists(dst):
            shutil.rmtree(dst)
        os.mkdir(dst)
    # Src path is a file, just copy it to dst
    if os.path.isfile(src):
        shutil.copy(src, dst)
        return
    # Src path is a directory
    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        if os.path.isdir(src_path):
            dst_path = os.path.join(dst, item)
            os.mkdir(dst_path)
        else:
            dst_path = dst
        copy_contents(src_path, dst_path)



def main():
    src = "./static"
    dst = "./public"
    copy_contents(src, dst)


if __name__ == "__main__":
    main()
