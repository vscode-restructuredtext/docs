"""``rst-example`` directive: show reStructuredText source and its output.

The same content is used for both, so examples cannot drift from the result.
Section titles are not supported inside the directive.
"""

from docutils import nodes
from sphinx.util.docutils import SphinxDirective


class RstExample(SphinxDirective):
    has_content = True

    def run(self):
        self.assert_has_content()
        source = "\n".join(self.content)
        code = nodes.literal_block(source, source, language="rst")
        result = nodes.container(classes=["rst-example-result"])
        self.state.nested_parse(self.content, self.content_offset, result)
        return [code, result]


def setup(app):
    app.add_directive("rst-example", RstExample)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
