def split_text_into_paragraphs(text: str) -> list[str]:
    """
    Découpe un texte en paragraphes sur base des doubles sauts de ligne.
    Nettoie les paragraphes vides.
    """
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    return paragraphs
