#!/usr/bin/env python3
"""
技能元数据验证脚本
检查所有 SKILL.md 文件的 YAML frontmatter 和必需字段
"""

import os
import sys
import re
import yaml
from pathlib import Path


def extract_frontmatter(content):
    """提取 YAML frontmatter"""
    if content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            try:
                return yaml.safe_load(parts[1])
            except yaml.YAMLError:
                return None
    return None


def validate_skill_file(file_path):
    """验证单个技能文件"""
    errors = []

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 检查 frontmatter
    frontmatter = extract_frontmatter(content)
    if not frontmatter:
        errors.append(f"{file_path}: 缺少 YAML frontmatter")
        return errors

    # 检查必需字段
    required_fields = ['name', 'description', 'type']
    for field in required_fields:
        if field not in frontmatter:
            errors.append(f"{file_path}: 缺少 '{field}' 字段")

    # 检查 type 值
    valid_types = ['component', 'interactive', 'workflow']
    if 'type' in frontmatter:
        if frontmatter['type'] not in valid_types:
            errors.append(f"{file_path}: 无效的 type 值 '{frontmatter['type']}'")

    # 检查 name 长度（Claude web 上传限制）
    if 'name' in frontmatter and len(frontmatter['name']) > 64:
        errors.append(f"{file_path}: name 超过 64 字符限制")

    # 检查 description 长度
    if 'description' in frontmatter and len(frontmatter['description']) > 200:
        errors.append(f"{file_path}: description 超过 200 字符限制")

    return errors


def check_section_structure(file_path):
    """检查技能文件的章节结构"""
    warnings = []

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 中英文章节名称映射
    required_sections = {
        'Purpose': ['## Purpose', '## 目的'],
        'Key Concepts': ['## Key Concepts', '## 关键概念'],
        'Application': ['## Application', '## 应用'],
        'Examples': ['## Examples', '## 示例'],
        'Common Pitfalls': ['## Common Pitfalls', '## 常见陷阱']
    }

    for section_name, variants in required_sections.items():
        if not any(variant in content for variant in variants):
            warnings.append(f"{file_path}: 缺少 '{section_name}' 章节")

    return warnings


def main():
    skills_dir = Path('skills')
    if not skills_dir.exists():
        print("错误: skills 目录不存在")
        sys.exit(1)

    all_errors = []
    all_warnings = []

    # 遍历所有 SKILL.md 文件
    for skill_dir in skills_dir.iterdir():
        if skill_dir.is_dir():
            skill_file = skill_dir / 'SKILL.md'
            if skill_file.exists():
                errors = validate_skill_file(skill_file)
                all_errors.extend(errors)

                warnings = check_section_structure(skill_file)
                all_warnings.extend(warnings)

    # 输出结果
    if all_errors:
        print("❌ 错误:")
        for error in all_errors:
            print(f"  - {error}")
        print()

    if all_warnings:
        print("⚠️  警告:")
        for warning in all_warnings:
            print(f"  - {warning}")
        print()

    if not all_errors and not all_warnings:
        print("✅ 所有技能文件验证通过!")
        sys.exit(0)
    elif not all_errors:
        print(f"⚠️  验证完成: {len(all_warnings)} 个警告, 0 个错误")
        sys.exit(0)
    else:
        print(f"❌ 验证失败: {len(all_errors)} 个错误, {len(all_warnings)} 个警告")
        sys.exit(1)


if __name__ == '__main__':
    main()
