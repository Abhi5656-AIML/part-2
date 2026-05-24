class ConversationManager:

    conversations = {}

    MAX_HISTORY = 5

    @staticmethod
    def add_message(
        farmer_id,
        role,
        message
    ):

        if farmer_id not in (
            ConversationManager.conversations
        ):

            ConversationManager.conversations[
                farmer_id
            ] = []

        ConversationManager.conversations[
            farmer_id
        ].append({

            "role": role,

            "message": message
        })

        ConversationManager.conversations[
            farmer_id
        ] = (

            ConversationManager
            .conversations[farmer_id]
            [-ConversationManager.MAX_HISTORY:]
        )

    @staticmethod
    def get_history(farmer_id):

        return (
            ConversationManager
            .conversations
            .get(farmer_id, [])
        )