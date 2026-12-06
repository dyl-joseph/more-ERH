"""Assemble the status addendum and the archived manuscript without re-rendering."""
import sys
from pypdf import PdfReader, PdfWriter

addendum, original, output = sys.argv[1:]
intro, prior = PdfReader(addendum, strict=True), PdfReader(original)
writer = PdfWriter()
writer.append(intro, outline_item="6 December: status and technical addendum")
writer.append(prior, outline_item="Earlier main manuscript (all 52 pages)")
writer.add_metadata({"/Title": "Dedekind ERH beyond the totally real case",
                     "/Subject": "6 December status update and earlier manuscript"})
writer.set_page_label(0, len(intro.pages)-1, style="/D", prefix="A-")
writer.set_page_label(len(intro.pages), len(writer.pages)-1, style="/D")
with open(output, "wb") as stream:
    writer.write(stream)
reopened = PdfReader(output, strict=True)
assert len(reopened.pages) == len(intro.pages) + len(prior.pages)
for i, page in enumerate([*intro.pages, *prior.pages]):
    assert page.get_contents().get_data() == reopened.pages[i].get_contents().get_data(), i
print(f"{len(intro.pages)} new pages + {len(prior.pages)} preserved pages.")
