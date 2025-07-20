# WibWob Draw : Project History
Each hypenated daylog should start with `---\n\n## Month DD YYYY` and end with `\n`

---

## July 20 2025
- Added basic ChatGPT v1 spec @research/chatgpt-ascii-art-py-CLI-tool-spec-v1.json
- Added @research/ChatGPT ASCII Art Generation Tools and Libraries Research.pdf
- RULE: humans and AIs must summarise each key task in a terse `## Month DD YYYY/n- List item with keyword summary and any file @dir/subdir/etc/filename.ext or www.website.com/links` format
- Added ChatGPT research summary and recommendations @research/chatgpt-research-thoughts.md based on its PDF
- Added @claude_ascii_art_libray_research.md
  - "Research into LLM code generation reveals that commands resembling natural language significantly improve generation accuracy."
- Added @claude_take_on_chatgpt_research.md
  - "Analysis reveals key missing elements: Asciimatics framework, registry pattern, AI integration, fluent API, longterm: cross-language features"
  - James: Asciimatics supports PyFig https://asciimatics.readthedocs.io/en/stable/rendering.html `renderer = FigletText("ASCIIMATICS", font='big')` and might handle most of our needs?
- Created MVP test suite plan based on research findings @test_existing_tools/TESTSUITE_README.md
  - "Test Asciimatics provides FigletText support, animation, and image-to-ASCII conversion"
- Implemented test_existing_tools.py with natural language command parser @test_existing_tools/test_existing_tools.py
  - "3 tests: text banner with border, diagonal animation, image-to-ASCII placement"
- Added requirements.txt for test dependencies @test_existing_tools/requirements.txt