#!/usr/bin/env python3
"""
内部链接检查脚本
验证技能文件之间的交叉引用链接
"""

import os
import re
import sys
from pathlib import Path


def find_skills():
    """获取所有技能目录"""
    skills_dir = Path('skills')
    if not skills_dir.exists():
        return {}

    skills = {}
    for skill_dir in skills_dir.iterdir():
        if skill_dir.is_dir():
            skill_file = skill_dir / 'SKILL.md'
            if skill_file.exists():
                skills[skill_dir.name] = skill_file

    return skills


def extract_links(content):
    """提取 markdown 链接"""
    # 匹配 [text](link) 格式
    link_pattern = r'\[([^\]]+)\]\(([^\)]+)\)'
    links = re.findall(link_pattern, content)
    return [link for _, link in links]


def check_links(skills):
    """检查所有链接"""
    errors = []

    for skill_name, skill_file in skills.items():
        with open(skill_file, 'r', encoding='utf-8') as f:
            content = f.read()

        links = extract_links(content)

        for link in links:
            # 跳过外部链接
            if link.startswith('http://') or link.startswith('https://'):
                continue

            # 跳过锚点链接
            if link.startswith('#'):
                continue

            # 跳过邮件链接
            if link.startswith('mailto:'):
                continue

            # 处理相对链接
            if link.startswith('skills/'):
                # 提取技能名称
                relative_path = link.replace('skills/', '')
                skill_ref = relative_path.split('/')[0]

                if skill_ref not in skills:
                    errors.append(f"{skill_file.name}: 链接到不存在的技能 '{skill_ref}'")

            elif link.endswith('.md'):
                # 检查引用其他 md 文件
                referenced_file = skill_file.parent / link
                if not referenced_file.exists():
                    # 可能是 skills 目录下的文件
                    if not (Path('skills') / link).exists():
                        errors.append(f"{skill_file.name}: 链接到不存在的文件 '{link}'")

    return errors


def main():
    print("🔗 检查内部链接...")

    skills = find_skills()
    print(f"找到 {len(skills)} 个技能")

    errors = check_links(skills)

    if errors:
        print("\n❌ 链接错误:")
        for error in errors:
            print(f"  - {error}")
        print(f"\n❌ 发现 {len(errors)} 个链接错误")
        sys.exit(1)
    else:
        print("✅ 所有内部链接验证通过!")
        sys.exit(0)


if __name__ == '__main__':
    main()
