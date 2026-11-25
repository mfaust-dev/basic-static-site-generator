class HTMLNode:
    def __init__(
            self,
            tag: str = None,
            value: str = None,
            children: list["HTMLNode"] = None,
            props: dict[str, str] = None,
    ) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self) -> None:
        raise NotImplementedError

    def props_to_html(self) -> str:
        if not self.props:
            return ""
        prop_list = []
        for prop in self.props or {}:
            prop_list.append(f'{prop}="{self.props[prop]}"')
        return f" {" ".join(prop_list)}"

    def __repr__(self) -> str:
        return (
            "HTMLNode("
            f"tag={self.tag}, "
            f"value={self.value}, "
            f"children={self.children!r}, "
            f"props={self.props!r})"
        )
