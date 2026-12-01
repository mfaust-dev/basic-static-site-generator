from parentnode import ParentNode
from textnode import *


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    blocks = [block.strip() for block in blocks if block.strip()]
    return blocks


def block_to_block_type(block: str) -> BlockType:
    matches = re.search(r"^#{1,6} ", block)
    if matches:
        return BlockType.HEADING
    matches = re.fullmatch(r"^`{3}\n.*`{3}\n?", block, re.DOTALL)
    if matches:
        return BlockType.CODE
    matches = re.fullmatch(r"^> ?[^\n]*(?:\n> ?[^\n]*)*\n?", block)
    if matches:
        return BlockType.QUOTE
    matches = re.fullmatch(r"^- [^\n]*(?:\n- [^\n]*)*\n?", block)
    if matches:
        return BlockType.UNORDERED_LIST
    lines = block.removesuffix("\n").split("\n")
    if all(line.startswith(f"{number}. ") for number, line in enumerate(lines, start=1)):
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.PARAGRAPH:
                node = create_paragraph_html_node(block)
            case BlockType.HEADING:
                node = create_heading_html_node(block)
            case BlockType.CODE:
                node = create_code_html_node(block)
            case BlockType.QUOTE:
                node = create_quote_html_node(block)
            case BlockType.UNORDERED_LIST:
                node = create_ul_html_node(block)
            case BlockType.ORDERED_LIST:
                node = create_ol_html_node(block)
        children.append(node)
    return ParentNode("div", children)


def text_to_children(text: str) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(text)
    nodes = [text_node_to_html_node(node) for node in text_nodes]
    return nodes


def create_paragraph_html_node(block: str) -> HTMLNode:
    block = block.replace("\n", " ")
    children = text_to_children(block)
    paragraph_node = ParentNode("p", children)
    return paragraph_node


def create_heading_html_node(block: str) -> HTMLNode:
    heading_level = len(block) - len(block.lstrip("#"))
    children = text_to_children(block[heading_level + 1:])
    heading_node = ParentNode(f"h{heading_level}", children)
    return heading_node


def create_code_html_node(block: str) -> HTMLNode:
    block = block.strip("```").lstrip("\n")
    text_node = TextNode(block, TextType.CODE)
    child = text_node_to_html_node(text_node)
    pre_node = ParentNode("pre", [child])
    return pre_node


def create_quote_html_node(block: str) -> HTMLNode:
    block = re.sub(r"^> ?", "", block, flags=re.MULTILINE)
    children = text_to_children(block)
    quote_node = ParentNode("blockquote", children)
    return quote_node


def create_ul_html_node(block: str) -> HTMLNode:
    children = []
    for list_item in block.splitlines():
        li_node_children = text_to_children(list_item[2:])
        li_node = ParentNode("li", li_node_children)
        children.append(li_node)
    ul_node = ParentNode("ul", children)
    return ul_node


def create_ol_html_node(block: str) -> HTMLNode:
    children = []
    for list_item in block.splitlines():
        li_children = text_to_children(list_item[3:])
        li_node = ParentNode("li", li_children)
        children.append(li_node)
    ol_node = ParentNode("ol", children)
    return ol_node
