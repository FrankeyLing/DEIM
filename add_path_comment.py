# add_path_comment.py
import os
import sys

def add_relative_path_comment():
    # 获取当前工作目录（项目根目录）
    project_root = os.getcwd()
    # 获取当前脚本的绝对路径（用于排除自身）
    current_script = os.path.abspath(__file__)
    
    # 支持的扩展名
    extensions = ('.py', '.yml', '.yaml')
    
    # 遍历项目目录
    for root, dirs, files in os.walk(project_root):
        for file in files:
            if file.lower().endswith(extensions):
                file_path = os.path.join(root, file)
                abs_path = os.path.abspath(file_path)
                
                # 跳过当前脚本
                if abs_path == current_script:
                    continue
                
                # 计算相对路径并统一为斜杠格式
                relative_path = os.path.relpath(abs_path, project_root).replace('\\', '/')
                comment_line = f"# {relative_path}\n"
                
                try:
                    # 读取文件内容
                    with open(file_path, 'r', encoding='utf-8') as f:
                        lines = f.readlines()
                    
                    # 确定目标行位置（检查第一行是否为shebang）
                    target_index = 1 if lines and lines[0].startswith('#!') else 0
                    
                    # 检查是否需要添加注释
                    if len(lines) > target_index and lines[target_index].startswith('# ') and relative_path in lines[target_index]:
                        continue  # 注释已存在，跳过
                    
                    # 确保shebang行有换行符
                    if target_index == 1 and lines and not lines[0].endswith('\n'):
                        lines[0] += '\n'
                    
                    # 插入注释行
                    lines.insert(target_index, comment_line)
                    
                    # 写回文件
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.writelines(lines)
                    
                    print(f"Added path comment to: {relative_path}")
                
                except Exception as e:
                    print(f"Error processing {relative_path}: {str(e)}", file=sys.stderr)

if __name__ == "__main__":
    add_relative_path_comment()
