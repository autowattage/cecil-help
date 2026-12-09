from nephthys.transcripts.transcript import Transcript


class Voyage(Transcript):
    """Transcript for Voyage"""

    program_name: str = "Voyage"
    program_owner: str = "U06FMCCDS1K"

    help_channel: str = "C0C5F8JGX4H"  # voyage-help
    ticket_channel: str = "C0CQYE9CFAA"  # voyage-tickets
    team_channel: str = "C0CR3577DS8"  # voyage-help-bts

    faq_link: str = "https://hackclub.enterprise.slack.com/docs/T0266FRGM/F0CQKK5T0JJ"  # Shredder FAQ

    first_ticket_create: str = f"""
        hi there (user), welcome to the voyage help channel! somebody will help you soon, but if you haven't already, read the <{faq_link}|FAQ> to make sure your question hasn't already been answered!
        if your question has been answered, please click the button below to mark your question as resolved!
        """
    ticket_create: str = f"somebody will help you soon! if you haven't already, check the <{faq_link}|faq> to make sure your question hasn't been answered already. click the button below to mark your question resolved!"
    resolve_ticket_button: str = "resolved! hooray!"
    ticket_resolve: str = f"<@{{user_id}}> marked this question as resolved! if needed, ask another question in <#{help_channel}>!"

    not_allowed_channel: str = f"hey, you're not supposed to be in this channel! let <@{program_owner}> know if that's wrong"
