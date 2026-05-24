class ContextWindowBuilder:

    @staticmethod
    def build(history):

        context = ""

        for chat in history:

            context += (
                f"{chat['role']}: "
                f"{chat['message']}\n"
            )

        return context