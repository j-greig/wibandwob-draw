## Test-Specific Guidance

### Visual Verification
- Do not declare issues fixed that require visual checking unless a human has verified them. For example - emoji rendering to an image.

### Retina Rendering
- For high-resolution outputs, use `generate_retina_outputs.py` which creates 2x and 4x scaled versions
- Terminal-style outputs (black background, green text) render best with Monaco/Menlo fonts
- Retina versions include subtle scanlines and glow effects for authentic terminal aesthetic
- Scale factors: 2x = retina display, 4x = super-retina for large format displays