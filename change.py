# 这个脚本的目的是使用由process_zrm_zux.py处理的到的ZRM_AUX-code_4.3_processed.txt字典文件，将魔然的辅助吗替换为ZRM_AUX-code_4.3.txt中的辅助码
import os
import re
def read_aux_codes(filepath):
    """读取ZRM辅助码文件，建立汉字到编码列表的映射"""
    char_to_codes = {}
    if not os.path.exists(filepath):
        print(f"文件不存在: {filepath}")
        return char_to_codes
    
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if '=' in line and not line.startswith('#'):
                parts = line.split('=')
                if len(parts) == 2:
                    char = parts[0]
                    code = parts[1]
                    if char not in char_to_codes:
                        char_to_codes[char] = []
                    char_to_codes[char].append(code)
    return char_to_codes

def process_dict_file(dict_filepath, aux_codes, output_filepath):
    """处理字典文件，生成新的输出文件"""
    if not os.path.exists(dict_filepath):
        print(f"文件不存在: {dict_filepath}")
        return
    
    # 记录已经处理过的汉字
    processed_chars = set()
    
    with open(dict_filepath, 'r', encoding='utf-8') as infile, \
         open(output_filepath, 'w', encoding='utf-8') as outfile:
        # 如果输出文件不为空，则退出
        if os.path.getsize(output_filepath) > 0:
            print("输出文件不为空，请检查！")
            return
        else :
            print("输出文件为空，开始处理...")

        # 处理剩余行
        for line in infile:
            line = line.rstrip('\n')
            if not line or (re.match(r'^(\W|[a-zA-Z]+).*', line) and re.match(r'^([^\u2e80-\u2ef3\u2f00-\u2fd5]|[a-zA-Z]+).*', line)):
                outfile.write(line + '\n')
                print(line)
                continue
            
            # 解析行内容
            parts = line.split('\t')
            if len(parts) >= 2:
                # 提取汉字和编码部分
                char_part = parts[0]
                code_part = parts[1]
                
                # 如果该汉字已经处理过，则忽略（不输出）
                if char_part in processed_chars:
                    continue
                
                if ';' in code_part:
                    code_parts = code_part.split(';')
                    if len(code_parts) == 2:
                        prefix_code = code_parts[0]  # 分号前的编码
                        suffix_code = code_parts[1]  # 分号后的编码
                        
                        # 检查汉字是否在辅助码文件中有对应编码
                        if char_part in aux_codes and aux_codes[char_part]:
                            # 标记该汉字已被处理
                            processed_chars.add(char_part)
                            
                            # 使用第一个辅助码替换分号后的编码
                            new_suffix_code = aux_codes[char_part][0]
                            new_code_part = prefix_code + ';' + new_suffix_code
                            
                            # 写入新行并添加标记
                            new_line = '\t'.join([char_part, new_code_part] + parts[2:])
                            outfile.write(new_line + ' #_#\n')
                            continue
            
            # 如果没有匹配或不需要替换，原样输出，并标记为已处理
            processed_chars.add(char_part)
            outfile.write(line + '\n')

def main():
    # 定义文件路径
    dict_file = 'moran.chars.dict.yaml'
    aux_file = 'ZRM_Aux-code_4.3_processed.txt' # 需要调用process_arm_codes.py处理的到
    output_file = 'moran.chars.processed.dict.yaml'
    
    # 读取辅助码文件
    print("正在读取辅助码文件...")
    aux_codes = read_aux_codes(aux_file)
    print(f"读取到 {len(aux_codes)} 个汉字的辅助编码")
    
    # 处理字典文件
    print("正在处理字典文件...")
    process_dict_file(dict_file, aux_codes, output_file)
    print(f"处理完成，结果已保存到 {output_file}")

if __name__ == '__main__':
    main()