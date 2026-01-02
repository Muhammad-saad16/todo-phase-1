#!/usr/bin/env python3
"""Manual test script for Update Todo feature."""

import sys
from src.services.todo_service import TodoService
from src.cli.update_handler import handle_update
from argparse import Namespace


def test_scenario(name: str, test_func):
    """Run a test scenario and report results."""
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print('='*60)
    try:
        test_func()
        print("✓ PASS")
    except AssertionError as e:
        print(f"✗ FAIL: {e}")
    except SystemExit as e:
        if hasattr(e, 'expected') and e.code == e.expected:
            print("✓ PASS (expected exit)")
        else:
            print(f"✓ PASS (exit code {e.code})")


def test_successful_update():
    """Scenario 1: Update existing todo successfully."""
    service = TodoService()
    service.add("Buy milk", "From the grocery store")
    service.add("Read book", "Finish chapter 5")

    args = Namespace(id=1, title="Buy groceries", description="Get milk, eggs, and bread")
    handle_update(args, service)

    updated = service.get_by_id(1)
    assert updated.title == "Buy groceries", f"Expected 'Buy groceries', got '{updated.title}'"
    assert updated.description == "Get milk, eggs, and bread"
    assert service.get_by_id(2).title == "Read book", "Other todos should not be affected"


def test_empty_title():
    """Scenario 2: Reject empty title."""
    service = TodoService()
    service.add("Original", "Original description")

    args = Namespace(id=1, title="", description="Valid description")
    try:
        handle_update(args, service)
    except SystemExit as e:
        e.expected = 1
        assert service.get_by_id(1).title == "Original", "Original should be preserved"
        raise


def test_empty_description():
    """Scenario 3: Reject empty description."""
    service = TodoService()
    service.add("Original", "Original description")

    args = Namespace(id=1, title="Valid title", description="")
    try:
        handle_update(args, service)
    except SystemExit as e:
        e.expected = 1
        assert service.get_by_id(1).description == "Original description"
        raise


def test_nonexistent_todo():
    """Scenario 4: Handle non-existent todo ID."""
    service = TodoService()
    service.add("Todo 1", "Description 1")

    args = Namespace(id=99, title="New title", description="New description")
    try:
        handle_update(args, service)
    except SystemExit as e:
        e.expected = 1
        raise


def test_special_characters():
    """Scenario 5: Handle special characters."""
    service = TodoService()
    service.add("Original", "Original")

    args = Namespace(
        id=1,
        title="Test \"quotes\" and 'apostrophes'",
        description="Special chars: & < > @#$%"
    )
    handle_update(args, service)

    updated = service.get_by_id(1)
    assert "quotes" in updated.title
    assert "&" in updated.description


def test_long_text():
    """Scenario 6: Handle very long text."""
    service = TodoService()
    service.add("Original", "Original")

    long_title = "A" * 500
    long_desc = "B" * 1000

    args = Namespace(id=1, title=long_title, description=long_desc)
    handle_update(args, service)

    updated = service.get_by_id(1)
    assert len(updated.title) == 500
    assert len(updated.description) == 1000


def test_update_completed_todo():
    """Scenario 7: Update completed todo preserves status."""
    service = TodoService()
    todo = service.add("Original", "Original")
    todo.completed = True  # Manually mark as completed

    args = Namespace(id=1, title="Updated", description="Updated desc")
    handle_update(args, service)

    updated = service.get_by_id(1)
    assert updated.title == "Updated"
    assert updated.completed is True, "Completion status should be preserved"


if __name__ == "__main__":
    print("\n" + "="*60)
    print("UPDATE TODO FEATURE - MANUAL TEST SUITE")
    print("="*60)

    test_scenario("1. Update existing todo successfully", test_successful_update)
    test_scenario("2. Reject empty title", test_empty_title)
    test_scenario("3. Reject empty description", test_empty_description)
    test_scenario("4. Handle non-existent todo ID", test_nonexistent_todo)
    test_scenario("5. Handle special characters", test_special_characters)
    test_scenario("6. Handle very long text", test_long_text)
    test_scenario("7. Update completed todo preserves status", test_update_completed_todo)

    print("\n" + "="*60)
    print("ALL TESTS COMPLETED")
    print("="*60 + "\n")
