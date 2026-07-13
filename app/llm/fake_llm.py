class FakeLLMClient:
    def generate(
        self,
        prompt: str,
        has_context: bool,
    ) -> str:
        if not has_context:
            return "目前知識庫沒有相關資訊。"

        if "RAID 建立流程" in prompt:
            return (
                "建立 RAID 的方式如下：\n"
                "1. 開啟 Storage Manager。\n"
                "2. 選擇 Create RAID。\n"
                "3. 選擇硬碟與 RAID 類型。\n"
                "4. 確認設定並開始建立。\n\n"
                "注意：建立前應先備份重要資料，"
                "部分流程可能會清除硬碟中的原有資料。"
            )

        if "FTP 設定方式" in prompt:
            return (
                "FTP 設定方式如下：\n"
                "1. 進入控制台。\n"
                "2. 選擇檔案服務。\n"
                "3. 開啟 FTP 功能。"
            )

        return "目前知識庫沒有相關資訊。"