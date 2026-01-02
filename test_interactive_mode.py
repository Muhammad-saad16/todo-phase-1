#!/usr/bin/env python3
"""Manual test script for Interactive Mode feature."""

from src.services.todo_service import TodoService
from src.main import parse_and_execute, show_help, run_interactive


def test_show_help():
    """Test 1: Help command displays all commands."""
    print("\n" + "="*60)
    print("TEST 1: Help command")
    print("="*60)
    show_help()
    print("✓ PASS - Help displayed")


def test_parse_add_command():
    """Test 2: Add command in interactive mode."""
    print("\n" + "="*60)
    print("TEST 2: Add command")
    print("="*60)
    service = TodoService()
    result = parse_and_execute('add "Test Todo" "Test Description"', service)
    assert result == False, "Add should not return True (exit)"
    assert len(service.list_all()) == 1, "Should have 1 todo"
    print("✓ PASS - Add command works")


def test_parse_list_command():
    """Test 3: List command in interactive mode."""
    print("\n" + "="*60)
    print("TEST 3: List command")
    print("="*60)
    service = TodoService()
    service.add("Task 1", "Description 1")
    service.add("Task 2", "Description 2")
    result = parse_and_execute("list", service)
    assert result == False
    print("✓ PASS - List command works")


def test_parse_exit_command():
    """Test 4: Exit command returns True."""
    print("\n" + "="*60)
    print("TEST 4: Exit command")
    print("="*60)
    service = TodoService()
    result = parse_and_execute("exit", service)
    assert result == True, "Exit should return True"
    print("✓ PASS - Exit command returns True")


def test_empty_input():
    """Test 5: Empty input handled gracefully."""
    print("\n" + "="*60)
    print("TEST 5: Empty input")
    print("="*60)
    service = TodoService()
    result = parse_and_execute("", service)
    assert result == False
    print("✓ PASS - Empty input handled")


def test_invalid_command():
    """Test 6: Invalid command shows error."""
    print("\n" + "="*60)
    print("TEST 6: Invalid command")
    print("="*60)
    service = TodoService()
    result = parse_and_execute("foo", service)
    assert result == False
    print("✓ PASS - Invalid command handled")


def test_session_persistence():
    """Test 7: Data persists across commands."""
    print("\n" + "="*60)
    print("TEST 7: Session persistence")
    print("="*60)
    service = TodoService()
    parse_and_execute('add "Task 1" "Desc 1"', service)
    parse_and_execute('add "Task 2" "Desc 2"', service)
    parse_and_execute('add "Task 3" "Desc 3"', service)
    todos = service.list_all()
    assert len(todos) == 3, "Should have 3 todos"
    print("✓ PASS - Data persists across multiple commands")


def test_update_command():
    """Test 8: Update command in interactive mode."""
    print("\n" + "="*60)
    print("TEST 8: Update command")
    print("="*60)
    service = TodoService()
    service.add("Old Title", "Old Desc")
    result = parse_and_execute('update 1 "New Title" "New Desc"', service)
    assert result == False
    todo = service.get_by_id(1)
    assert todo.title == "New Title"
    print("✓ PASS - Update command works")


def test_delete_command():
    """Test 9: Delete command in interactive mode."""
    print("\n" + "="*60)
    print("TEST 9: Delete command")
    print("="*60)
    service = TodoService()
    service.add("Task", "Desc")
    result = parse_and_execute("delete 1", service)
    assert result == False
    assert len(service.list_all()) == 0
    print("✓ PASS - Delete command works")


def test_complete_command():
    """Test 10: Complete command in interactive mode."""
    print("\n" + "="*60)
    print("TEST 10: Complete command")
    print("="*60)
    service = TodoService()
    service.add("Task", "Desc")
    result = parse_and_execute("complete 1", service)
    assert result == False
    todo = service.get_by_id(1)
    assert todo.completed == True
    print("✓ PASS - Complete command works")


def test_unclosed_quotes():
    """Test 11: Unclosed quotes error handling."""
    print("\n" + "="*60)
    print("TEST 11: Unclosed quotes")
    print("="*60)
    service = TodoService()
    result = parse_and_execute('add "Title without closing', service)
    assert result == False
    print("✓ PASS - Unclosed quotes handled")


def test_quotes_in_text():
    """Test 12: Quotes within text handled correctly."""
    print("\n" + "="*60)
    print("TEST 12: Quotes in text")
    print("="*60)
    service = TodoService()
    result = parse_and_execute('add "Review Bob\'s PR" "Check code"', service)
    assert result == False
    todos = service.list_all()
    assert len(todos) == 1
    assert todos[0].title == "Review Bob's PR"
    print("✓ PASS - Quotes in text handled")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("INTERACTIVE MODE - MANUAL TEST SUITE")
    print("="*60)

    test_show_help()
    test_parse_add_command()
    test_parse_list_command()
    test_parse_exit_command()
    test_empty_input()
    test_invalid_command()
    test_session_persistence()
    test_update_command()
    test_delete_command()
    test_complete_command()
    test_unclosed_quotes()
    test_quotes_in_text()

    print("\n" + "="*60)
    print("ALL TESTS COMPLETED SUCCESSFULLY")
    print("="*60 + "\n")
