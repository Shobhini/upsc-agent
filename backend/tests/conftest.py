import os
import pytest

# Set a dummy API key so config loads without error in tests
os.environ.setdefault("ANTHROPIC_API_KEY", "test-key-not-real")
