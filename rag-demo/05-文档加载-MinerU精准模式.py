from dotenv import load_dotenv
from mineru import MinerU
import os
load_dotenv()
# Precision模式，需要Token ，可以到官网申请 https://mineru.net
# 创建客户端
client = MinerU(os.getenv("MINERU_TOKEN"))
# 解析文件，支持各种自定义参数，例如：language、ocr、
result = client.extract("./resources/贵州茅台研报.pdf")
# 输出到本地
result.save_markdown("./resources/output/r2.md", True)