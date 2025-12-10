# Unit tests for Task model
import pytest
from src.models.task import create_task


class TestCreateTask:
    """Tests for create_task function."""

    def test_create_task_with_title_and_description(self):
        """T013: Test create_task with valid title and description."""
        task = create_task(
            id=1,
            title="Buy groceries",
            description="Milk, eggs, bread"
        )

        assert task["id"] == 1
        assert task["title"] == "Buy groceries"
        assert task["description"] == "Milk, eggs, bread"
        assert task["status"] is False

    def test_create_task_with_title_only(self):
        """T014: Test create_task with title only (description defaults to empty)."""
        task = create_task(id=1, title="Call mom")

        assert task["id"] == 1
        assert task["title"] == "Call mom"
        assert task["description"] == ""
        assert task["status"] is False

    def test_create_task_has_exactly_four_attributes(self):
        """Verify task has exactly 4 attributes per Constitution Principle I."""
        task = create_task(id=1, title="Test task", description="Test")

        assert len(task) == 4
        assert set(task.keys()) == {"id", "title", "description", "status"}

    def test_create_task_status_defaults_to_false(self):
        """Verify status defaults to False (incomplete)."""
        task = create_task(id=1, title="Test")

        assert task["status"] is False

    def test_create_task_can_set_status_to_true(self):
        """Verify status can be set to True (complete)."""
        task = create_task(id=1, title="Done task", status=True)

        assert task["status"] is True
