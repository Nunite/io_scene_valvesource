# from PIL import Image
# import os
# from sys import argv

# def convert_to_8bit_bmp_with_resize(input_image_path, size=(512, 512)):
#     # 从输入路径中获取文件名和扩展名
#     file_name, ext = os.path.splitext(os.path.basename(input_image_path))
#     # 设置输出文件路径，使用同一目录下的.bmp扩展名
#     output_image_path = os.path.join(os.path.dirname(input_image_path), f"{file_name}.bmp")
    
#     # 打开图片文件
#     image = Image.open(input_image_path)
    
#     # 将图片调整为指定大小
#     resized_image = image.resize(size, resample=Image.LANCZOS)
    
#     # 转换图片为8位颜色深度，使用最近邻算法来减少颜色
#     image_8bit = resized_image.convert('P', palette=Image.ADAPTIVE, colors=256)
    
#     # 保存为BMP格式
#     image_8bit.save(output_image_path, format='BMP')
    
#     return output_image_path

# def main(input_image_path):
#     # 调用函数并打印结果
#     output_path = convert_to_8bit_bmp_with_resize(input_image_path)
#     print(f"Bmp file created at: {output_path}")

# # 允许从命令行直接执行并传入参数
# if __name__ == "__main__":
#     if len(argv) < 2:
#         print("Error: Please provide the input image path as an argument.")
#         print("Usage: convert_image.py <input_image_path>")
#     else:
#         main(argv[1])
