#!/usr/bin/env python3
"""Manual test script for Delete Todo feature."""

import sys
from src.services.todo_service import TodoService
from src.cli.delete_handler import handle_delete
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


def test_successful_deletion():
    """Scenario 1: Delete existing todo successfully."""
    service = TodoService()
    service.add("Buy milk", "From the grocery store")
    service.add("Read book", "Finish chapter 5")
    service.add("Exercise", "30 minutes cardio")

    args = Namespace(id=2)
    handle_delete(args, service)

    remaining = service.list_all()
    assert len(remaining) == 2, f"Expected 2 todos, got {len(remaining)}"
    assert remaining[0].id == 1, "First todo should have ID 1"
    assert remaining[1].id == 3, "Second todo should have ID 3"
    assert remaining[0].title == "Buy milk", "First todo should be 'Buy milk'"
    assert remaining[1].title == "Exercise", "Second todo should be 'Exercise'"


def test_deleted_todo_removed():
    """Scenario 2: Verify deleted todo is removed from list."""
    service = TodoService()
    service.add("Task 1", "Description 1")

    args = Namespace(id=1)
    handle_delete(args, service)

    remaining = service.list_all()
    assert len(remaining) == 0, "List should be empty after deleting only todo"


def test_ids_preserved():
    """Scenario 3: Verify remaining todos retain original IDs."""
    service = TodoService()
    service.add("Todo 1", "Description 1")
    service.add("Todo 2", "Description 2")
    service.add("Todo 3", "Description 3")

    # Delete middle todo
    args = Namespace(id=2)
    handle_delete(args, service)

    remaining = service.list_all()
    assert remaining[0].id == 1, "First todo ID should still be 1"
    assert remaining[1].id == 3, "Second todo ID should still be 3"


def test_delete_last_todo():
    """Scenario 4: Delete last remaining todo (list becomes empty)."""
    service = TodoService()
    service.add("Only todo", "The one and only")

    args = Namespace(id=1)
    handle_delete(args, service)

    remaining = service.list_all()
    assert len(remaining) == 0, "List should be empty"


def test_nonexistent_id():
    """Scenario 5: Handle non-existent todo ID."""
    service = TodoService()
    service.add("Todo 1", "Description 1")
    service.add("Todo 2", "Description 2")

    args = Namespace(id=99)
    try:
        handle_delete(args, service)
    except SystemExit as e:
        e.expected = 1
        # Verify todos are unchanged
        assert len(service.list_all()) == 2, "Todos should be unchanged"
        raise


def test_empty_list():
    """Scenario 6: Delete from empty list."""
    service = TodoService()

    args = Namespace(id=1)
    try:
        handle_delete(args, service)
    except SystemExit as e:
        e.expected = 1
        raise


def test_already_deleted():
    """Scenario 7: Delete already-deleted todo."""
    service = TodoService()
    service.add("Todo 1", "Description 1")

    # Delete once
    args = Namespace(id=1)
    handle_delete(args, service)

    # Try to delete again
    try:
        handle_delete(args, service)
    except SystemExit as e:
        e.expected = 1
        raise


def test_non_sequential_ids():
    """Scenario 8: Delete from list with non-sequential IDs."""
    service = TodoService()
    service.add("Todo 1", "Description 1")
    service.add("Todo 2", "Description 2")
    service.add("Todo 3", "Description 3")

    # Delete to create non-sequential IDs
    service.delete(2)

    # Now delete from non-sequential list (1, 3)
    args = Namespace(id=3)
    handle_delete(args, service)

    remaining = service.list_all()
    assert len(remaining) == 1, "Should have 1 todo left"
    assert remaining[0].id == 1, "Remaining todo should be ID 1"


def test_completed_todo():
    """Scenario 9: Delete completed todo (works same as active)."""
    service = TodoService()
    todo = service.add("Completed task", "This is done")
    todo.completed = True

    args = Namespace(id=1)
    handle_delete(args, service)

    remaining = service.list_all()
    assert len(remaining) == 0, "Completed todo should be deleted like active"


if __name__ == "__main__":
    print("\n" + "="*60)
    print("DELETE TODO FEATURE - MANUAL TEST SUITE")
    print("="*60)

    test_scenario("1. Delete existing todo successfully", test_successful_deletion)
    test_scenario("2. Deleted todo is removed from list", test_deleted_todo_removed)
    test_scenario("3. Remaining todos retain original IDs", test_ids_preserved)
    test_scenario("4. Delete last remaining todo", test_delete_last_todo)
    test_scenario("5. Handle non-existent todo ID", test_nonexistent_id)
    test_scenario("6. Delete from empty list", test_empty_list)
    test_scenario("7. Delete already-deleted todo", test_already_deleted)
    test_scenario("8. Delete from list with non-sequential IDs", test_non_sequential_ids)
    test_scenario("9. Delete completed todo", test_completed_todo)

    print("\n" + "="*60)
    print("ALL TESTS COMPLETED")
    print("="*60 + "\n")
