#!/usr/bin/env python3
"""
翻译完整性检查脚本
检查根目录文档是否包含中文内容
"""

import os
import sys
import re
from pathlib import Path


# 需要检查中文的根目录文件
ROOT_DOCS = [
    'README.md',
    'CLAUDE.md',
    'AGENTS.md',
    'CONTRIBUTING.md',
    'PLANS.md',
    'MARKETPLACE_STRATEGY.md',
]

# 需要检查的子目录
SUBDIRS = [
    'docs',
    'research',
    'app',
]


def has_chinese(text):
    """检查文本是否包含中文字符"""
    # 中文字符 Unicode 范围: \u4e00-\u9fff
    return bool(re.search(r'[\u4e00-\u9fff]', text))


def check_file(file_path):
    """检查文件是否包含中文"""
    if not file_path.exists():
        return None

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    return has_chinese(content)


def main():
    print("🔍 检查翻译完整性...\n")

    issues = []

    # 检查根目录文档
    print("📄 根目录文档:")
    for doc in ROOT_DOCS:
        file_path = Path(doc)
        result = check_file(file_path)
        if result is None:
            status = "⚠️ 不存在"
            issues.append(f"缺少 {doc}")
        elif result:
            status = "✅"
        else:
            status = "❌ 无中文"
            issues.append(f"{doc} 缺少中文翻译")

        print(f"  {status} {doc}")

    # 检查子目录
    for subdir in SUBDIRS:
        subdir_path = Path(subdir)
        if not subdir_path.exists():
            print(f"\n⚠️ 目录不存在: {subdir}")
            continue

        print(f"\n📁 {subdir}/:")

        for md_file in subdir_path.rglob('*.md'):
            result = check_file(md_file)
            relative_path = str(md_file)

            if result is None:
                status = "⚠️"
            elif result:
                status = "✅"
            else:
                status = "❌"
                issues.append(f"缺少中文: {relative_path}")

            # 只显示前几个文件的详细状态
            if len(list(subdir_path.rglob('*.md'))) < 20:
                print(f"  {status} {relative_path}")

    # 总结
    print("\n" + "=" * 50)
    if issues:
        print(f"❌ 发现 {len(issues)} 个问题:")
        for issue in issues[:10]:  # 只显示前10个
            print(f"  - {issue}")
        if len(issues) > 10:
            print(f"  ... 还有 {len(issues) - 10} 个问题")
        sys.exit(1)
    else:
        print("✅ 所有文档翻译完整!")
        sys.exit(0)


if __name__ == '__main__':
    main()
