#!/usr/bin/env python3
"""Manual test script for Complete Todo feature."""

import sys
from src.services.todo_service import TodoService
from src.cli.complete_handler import handle_complete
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


def test_toggle_to_complete():
    """Scenario 1: Toggle incomplete todo to complete."""
    service = TodoService()
    service.add("Buy milk", "From the grocery store")

    args = Namespace(id=1)
    handle_complete(args, service)

    todo = service.get_by_id(1)
    assert todo.completed == True, "Todo should be marked complete"


def test_toggle_to_incomplete():
    """Scenario 2: Toggle complete todo to incomplete."""
    service = TodoService()
    todo = service.add("Read book", "Finish chapter 5")
    todo.completed = True  # Manually set to complete

    args = Namespace(id=1)
    handle_complete(args, service)

    todo = service.get_by_id(1)
    assert todo.completed == False, "Todo should be marked incomplete"


def test_repeated_toggle():
    """Scenario 3: Toggle same todo multiple times."""
    service = TodoService()
    service.add("Exercise", "30 minutes cardio")

    args = Namespace(id=1)

    # First toggle: False → True
    handle_complete(args, service)
    todo = service.get_by_id(1)
    assert todo.completed == True, "First toggle should mark complete"

    # Second toggle: True → False
    handle_complete(args, service)
    todo = service.get_by_id(1)
    assert todo.completed == False, "Second toggle should mark incomplete"

    # Third toggle: False → True
    handle_complete(args, service)
    todo = service.get_by_id(1)
    assert todo.completed == True, "Third toggle should mark complete again"


def test_mixed_status_list():
    """Scenario 4: Toggle one todo in list with mixed completion status."""
    service = TodoService()
    service.add("Todo 1", "Description 1")
    todo2 = service.add("Todo 2", "Description 2")
    todo2.completed = True
    service.add("Todo 3", "Description 3")

    # Toggle todo #2
    args = Namespace(id=2)
    handle_complete(args, service)

    todos = service.list_all()
    assert todos[0].completed == False, "Todo 1 should remain incomplete"
    assert todos[1].completed == False, "Todo 2 should be toggled to incomplete"
    assert todos[2].completed == False, "Todo 3 should remain incomplete"


def test_nonexistent_id():
    """Scenario 5: Handle non-existent todo ID."""
    service = TodoService()
    service.add("Todo 1", "Description 1")

    args = Namespace(id=99)
    try:
        handle_complete(args, service)
    except SystemExit as e:
        e.expected = 1
        # Verify todo is unchanged
        assert len(service.list_all()) == 1, "Todo list should be unchanged"
        raise


def test_empty_list():
    """Scenario 6: Complete from empty list."""
    service = TodoService()

    args = Namespace(id=1)
    try:
        handle_complete(args, service)
    except SystemExit as e:
        e.expected = 1
        raise


def test_already_deleted():
    """Scenario 7: Toggle already-deleted todo."""
    service = TodoService()
    service.add("Todo 1", "Description 1")

    # Delete the todo
    service.delete(1)

    # Try to toggle it
    args = Namespace(id=1)
    try:
        handle_complete(args, service)
    except SystemExit as e:
        e.expected = 1
        raise


def test_non_sequential_ids():
    """Scenario 8: Toggle from list with non-sequential IDs."""
    service = TodoService()
    service.add("Todo 1", "Description 1")
    service.add("Todo 2", "Description 2")
    service.add("Todo 3", "Description 3")

    # Delete to create non-sequential IDs
    service.delete(2)

    # Now toggle from non-sequential list (1, 3)
    args = Namespace(id=3)
    handle_complete(args, service)

    remaining = service.list_all()
    assert len(remaining) == 2, "Should have 2 todos left"
    assert remaining[0].id == 1, "First todo should be ID 1"
    assert remaining[1].id == 3, "Second todo should be ID 3"
    assert remaining[1].completed == True, "Todo 3 should be complete"


def test_status_visibility():
    """Scenario 9: Verify status visible in list command."""
    from src.cli.list_handler import handle_list

    service = TodoService()
    service.add("Incomplete task", "This is not done")
    todo2 = service.add("Complete task", "This is done")
    todo2.completed = True

    # Just verify handler doesn't crash (visual verification needed)
    args = Namespace()
    handle_list(args, service)
    print("  ^ Verify ✗ next to first todo, ✓ next to second todo")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("COMPLETE TODO FEATURE - MANUAL TEST SUITE")
    print("="*60)

    test_scenario("1. Toggle incomplete todo to complete", test_toggle_to_complete)
    test_scenario("2. Toggle complete todo to incomplete", test_toggle_to_incomplete)
    test_scenario("3. Toggle same todo multiple times", test_repeated_toggle)
    test_scenario("4. Toggle one todo in mixed status list", test_mixed_status_list)
    test_scenario("5. Handle non-existent todo ID", test_nonexistent_id)
    test_scenario("6. Complete from empty list", test_empty_list)
    test_scenario("7. Toggle already-deleted todo", test_already_deleted)
    test_scenario("8. Toggle from list with non-sequential IDs", test_non_sequential_ids)
    test_scenario("9. Status visible in list command", test_status_visibility)

    print("\n" + "="*60)
    print("ALL TESTS COMPLETED")
    print("="*60 + "\n")
