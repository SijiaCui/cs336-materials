#!/usr/bin/env bash
# 按需拉取官方材料（git 子模块，浅克隆）。
#
# 用法:
#   ./scripts/fetch.sh                 # 等同于 all
#   ./scripts/fetch.sh 2026            # 2026 讲义 + 作业
#   ./scripts/fetch.sh 2025 lectures   # 只要 2025 讲义
#   ./scripts/fetch.sh 2024 assignments
#   ./scripts/fetch.sh website         # 官网源码（含 2024/2025 存档页）
#   ./scripts/fetch.sh all             # 全部 19 个子模块（检出约 700 MB，含大量 PDF）
set -euo pipefail
cd "$(dirname "$0")/.."

what="${1:-all}"
part="${2:-}"

case "$what" in
  all)     paths=(official) ;;
  website) paths=(official/website) ;;
  2024|2025|2026)
    case "$part" in
      "")          paths=("official/lectures/spring$what" "official/assignments/spring$what") ;;
      lectures)    paths=("official/lectures/spring$what") ;;
      assignments) paths=("official/assignments/spring$what") ;;
      *) echo "未知类别: $part（可选 lectures / assignments）" >&2; exit 1 ;;
    esac ;;
  -h|--help) sed -n '2,11p' "$0"; exit 0 ;;
  *) echo "未知参数: $what（可选 2024 / 2025 / 2026 / website / all）" >&2; exit 1 ;;
esac

git submodule update --init --depth 1 --jobs 4 -- "${paths[@]}"
echo "完成：${paths[*]}"
