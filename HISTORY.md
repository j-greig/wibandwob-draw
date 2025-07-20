# WibWob Draw : Project History
Each hypenated daylog should start with `---\n\n## Month DD YYYY` and end with `\n`

---

## July 20 2025
- Added basic ChatGPT v1 spec @research/chatgpt-ascii-art-py-CLI-tool-spec-v1.json
- Added @research/ChatGPT ASCII Art Generation Tools and Libraries Research.pdf
- RULE: humans and AIs must summarise each key task in a terse `## Month DD YYYY/n- List item with keyword summary and any file @dir/subdir/etc/filename.ext or www.website.com/links` format
- Added ChatGPT research summary and recommendations @research/chatgpt-research-thoughts.md based on its PDF
- Added @claude_ascii_art_libray_research.md
  - Key quote: "Research into LLM code generation reveals that commands resembling natural language significantly improve generation accuracy."
- Added @claude_take_on_chatgpt_research.md
  - >Analysis reveals key missing elements: Asciimatics framework, registry pattern, AI integration, fluent API, longterm: cross-language features
  - James: Asciimatics supports PyFig https://asciimatics.readthedocs.io/en/stable/rendering.html `renderer = FigletText("ASCIIMATICS", font='big')` and might handle most of our needs?
- Created MVP test suite plan based on research findings @test_existing_tools/TESTSUITE_README.md
  - Test Asciimatics provides FigletText support, animation, and image-to-ASCII conversion
- Implemented test_existing_tools.py with natural language command parser @test_existing_tools/test_existing_tools.py
  - 3 tests: text banner with border, diagonal animation, image-to-ASCII placement"
- Added requirements.txt for test dependencies @test_existing_tools/requirements.txt
- Moved test_existing_tools to @tests/test_existing_tools/ for better organization
- Executed MVP test suite with successful results @tests/test_existing_tools/TESTSUITE_RESULTS.md
  - All 3 tests passed: FigletText banner rendering, star animation, and image-to-ASCII conversion
  - Asciimatics proves AI-friendly with natural language parsing working effectively
- Created advanced features test suite @tests/test_existing_tools_followup/test_advanced_features.py
  - Test 4: Custom export functionality using Screen.get_from() method
  - Test 5: Copy/paste primitive placement with woman.txt ASCII art @tests/test_existing_tools_followup/primitives/woman.txt
  - Test 6: Pattern fill area with primitive repetition and spacing
  - Test 7: Step repeat diagonal with natural language command parsing
- Documented export research findings @tests/test_existing_tools_followup/export_research.md
  - "Asciimatics requires custom export implementation via screen scraping"
  - No built-in save methods, must use Screen.get_from() for file output
- Executed advanced features test suite with ALL TESTS PASSING ✅ @tests/test_existing_tools_followup/FOLLOWUP_RESULTS.md
  - Test 4: Export capabilities - custom Screen.get_from() method works perfectly
  - Test 5: Copy/paste primitive placement - progressive rendering creates animation potential
  - Test 6: Pattern fill with primitives - excellent grid layout and visual feedback
  - Test 7: Step repeat diagonal - natural language command parsing successful
  - All exported files generated in outputs/ folder proving export functionality