from os import path
from sys import argv


def fsmdcut(filename, max_triangles):
    ismesh = False
    refcon = []
    pref = []
    suffix = "end\n"

    with open(filename, "r") as f:
        refcon = f.readlines()

    for l in refcon:
        if "triangles" in l:
            ismesh = True
            pi = refcon.index(l)
            pref = refcon[:pi] + ["triangles\n"]
            refcon = refcon[pi + 1 :]
            refcon.pop()  # Remove 'end'
            break

    num_triangles = len(refcon) // 4
    body_lines = []
    if not ismesh:
        print(f'"{path.basename(filename)}" is not a reference file.')
        return ""
    elif num_triangles <= max_triangles:
        print(f'"{path.basename(filename)}": cutting not needed, mesh fits into limit.')
        body_string = f'$body "studio" "{path.basename(filename).replace(".SMD", "").replace(".smd", "")}"'
        print("body_string", body_string)
        return body_string

    else:
        print(f'Cutting "{path.basename(filename)}"...')

    num_files = (num_triangles + max_triangles - 1) // max_triangles

    for i in range(num_files):
        output_filename = (
            filename.replace(".SMD", "").replace(".smd", "") + f"_P{i + 1}.smd"
        )
        print(f'Writing "{output_filename}"')
        with open(output_filename, "w") as f:
            start = i * max_triangles * 4
            end = min(start + (max_triangles * 4), len(refcon))
            f.writelines(pref + refcon[start:end] + [suffix])

        # 构造 $body 行并添加到 body_lines 列表中
        body_line = f'$body "studio" "{path.basename(filename).replace(".SMD", "").replace(".smd", "")}_P{i + 1}"'
        body_lines.append(body_line)

    # 将 body_lines 列表转换为字符串并保存到文件
    body_string = "\n".join(body_lines)
    print("body_string", body_string)
    return body_string

    directory = path.dirname(filename)

    body_lines_filepath = path.join(directory, "body_lines.txt")
    with open(body_lines_filepath, "w") as f:
        f.write(body_string)

    print(f'"{path.basename(filename)}" successfully cut, {num_files} files created.')
    print("INFO: You can copy these lines and paste them into the .qc file content.")

    # for i in range(num_files):
    # print(f'$body "studio" "{path.basename(filename).replace(".SMD", "").replace(".smd", "")}_P{i + 1}"')


def main(filepath, max_triangles):
    max_triangles = int(max_triangles)
    return fsmdcut(filepath, max_triangles)


# This block allows for direct execution with arguments
if __name__ == "__main__":
    if len(argv) < 3:
        print("Error: Please provide the filepath and max_triangles as arguments.")
        print("Usage: smdcutpy.py <filepath> <max_triangles>")
    else:
        main(argv[1], int(argv[2]))
