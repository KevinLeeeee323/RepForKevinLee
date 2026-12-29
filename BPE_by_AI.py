def train_bpe(strings, k):
    # ---------- 初始化：只执行一次 ----------

    # 每个字符串最初都切成单个字符
    # 例如 ["low", "lower"]
    # 变成 [["l", "o", "w"], ["l", "o", "w", "e", "r"]]
    C = [list(text) for text in strings]

    # 初始词表：语料中所有不同的字符
    V = set()
    for tokens in C:
        for token in tokens:
            V.add(token)

    # 按顺序记录每一轮学到的合并规则
    merges = []

    # ---------- 训练：最多合并 k 轮 ----------

    for step in range(k):

        # 1. 重新统计当前语料中，各种相邻 token 对的出现次数
        pair_counts = {}

        for tokens in C:
            for j in range(len(tokens) - 1):
                pair = (tokens[j], tokens[j + 1])

                pair_counts[pair] = pair_counts.get(pair, 0) + 1

        # 没有相邻对，说明已经无法继续合并
        if not pair_counts:
            break

        # 2. 选择出现次数最多的一对
        # 如果并列，这里选择最先被统计到的一对
        best_pair = max(pair_counts, key=pair_counts.get)

        left, right = best_pair
        new_token = left + right

        # 3. 更新词表，并记录规则
        V.add(new_token)
        merges.append((left, right))

        # 4. 在整个语料中，合并这一对相邻 token
        new_C = []

        for tokens in C:
            new_tokens = []
            j = 0

            while j < len(tokens):

                # 当前 token 和下一个 token 恰好组成 best_pair
                if (
                    j + 1 < len(tokens)
                    and tokens[j] == left
                    and tokens[j + 1] == right
                ):
                    new_tokens.append(new_token)
                    j += 2     # 两个旧 token 已经合成一个，跳过两项

                else:
                    new_tokens.append(tokens[j])
                    j += 1     # 没有匹配，保留当前 token

            new_C.append(new_tokens)

        # 下一轮必须在更新后的切分上重新统计
        C = new_C

    # ---------- 所有轮次结束后，再返回 ----------

    return V, merges