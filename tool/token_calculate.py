import os

# 使用安全认证AK/SK鉴权，通过环境变量方式初始化;
os.environ["QIANFAN_AK"] = ""
os.environ["QIANFAN_SK"] = ""

from qianfan.resources.tools import tokenizer

text = "这是1段text(混合中英文）"
token_cnt = tokenizer.Tokenizer().count_tokens(
    text=text,
    mode='remote',
    model="ernie-bot-4"
)
print(token_cnt)
