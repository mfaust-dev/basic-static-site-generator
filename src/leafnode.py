from htmlnode import HTMLNode


class LeafNode(HTMLNode):
    def __init__(self, tag: str, value: str, props: dict[str, str] = None) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if not self.value:
            raise ValueError("LeafNodes must have a value.")
        if not self.tag:
            return self.value
        html_list = [self.tag]
        for prop in self.props or {}:
            html_list.append(f'{prop}="{self.props[prop]}"')
        return f"<{' '.join(html_list)}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return (
            "LeafNode("
            f"tag={self.tag}, "
            f"value={self.value}, "
            f"props={self.props!r})"
        )
