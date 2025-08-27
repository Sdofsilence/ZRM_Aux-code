# 这个脚本的作用使处理ZRM_Aux-code_***.txt文件,把只有两个字母的行保留下来，排除只有一个字母的行，且把相同字符放在相邻行中

def process_file(input_file, output_file):
    """
    处理ZRM_Aux文件：
    1. 排除只有一个字母的行
    2. 保留含有两个字母的行
    3. 将开头中文字符相同的行归类到一起
    """
    
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # 过滤掉只有一个字母的行，保留含有两个字母的行
    filtered_lines = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # 分割等号左右部分
        if '=' in line:
            parts = line.split('=')
            if len(parts) == 2:
                chinese_char = parts[0]
                pinyin_code = parts[1]
                
                # 只保留拼音码长度为2的行
                if len(pinyin_code) == 2:
                    filtered_lines.append(line)
    
    # 按照开头中文字符分组
    char_groups = {}
    for line in filtered_lines:
        chinese_char = line.split('=')[0]
        if chinese_char not in char_groups:
            char_groups[chinese_char] = []
        char_groups[chinese_char].append(line)
    
    # 将相同开头字符的行放在一起
    sorted_lines = []
    for char in sorted(char_groups.keys()):
        sorted_lines.extend(char_groups[char])
    
    # 写入输出文件
    with open(output_file, 'w', encoding='utf-8') as f:
        for line in sorted_lines:
            f.write(line + '\n')

if __name__ == "__main__":
    input_file = "ZRM_Aux-code_4.3.txt"
    output_file = "ZRM_Aux-code_4.3_processed.txt"
    
    process_file(input_file, output_file)
    print(f"处理完成，结果已保存到 {output_file}")