from mineru import MinerU
import os

# Flash 模式，无需Token
# 创建客户端
client = MinerU()
# 解析文件
result = client.flash_extract("./resources/贵州茅台研报.pdf")
# 输出到本地
result.save_markdown("./resources/output/r1.md")