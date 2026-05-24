class MemoryRanker:

    PRIORITY = {

        "disease_issue": 5,

        "irrigation_issue": 4,

        "fertilizer_issue": 3
    }

    @staticmethod
    def rank(memories):

        return sorted(

            memories,

            key=lambda x: (
                MemoryRanker
                .PRIORITY.get(
                    x["type"],
                    1
                )
            ),

            reverse=True
        )