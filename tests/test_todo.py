"""TodoListクラスのテスト。"""

import sys
from pathlib import Path

import pytest

# src/ をインポートパスに追加する
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from todo import TodoList  # noqa: E402


def test_add_タスクを追加できる() -> None:
    """タスクを追加するとIDが採番され、一覧に反映される。"""
    todos = TodoList()
    todo = todos.add("買い物に行く")

    assert todo.id == 1
    assert todo.title == "買い物に行く"
    assert todo.done is False
    assert len(todos.list_all()) == 1


def test_add_連番でIDが採番される() -> None:
    """複数追加するとIDが1ずつ増える。"""
    todos = TodoList()
    first = todos.add("タスクA")
    second = todos.add("タスクB")

    assert first.id == 1
    assert second.id == 2


def test_add_前後の空白は除去される() -> None:
    """タイトルの前後の空白は除去される。"""
    todos = TodoList()
    todo = todos.add("  掃除する  ")

    assert todo.title == "掃除する"


def test_add_空文字はエラーになる() -> None:
    """空文字や空白のみを追加するとValueErrorになる。"""
    todos = TodoList()
    with pytest.raises(ValueError):
        todos.add("")
    with pytest.raises(ValueError):
        todos.add("   ")


def test_list_追加順で取得できる() -> None:
    """listは追加した順序でタスクを返す。"""
    todos = TodoList()
    todos.add("1番目")
    todos.add("2番目")

    titles = [t.title for t in todos.list_all()]
    assert titles == ["1番目", "2番目"]


def test_complete_タスクを完了にできる() -> None:
    """completeでタスクが完了済みになる。"""
    todos = TodoList()
    todos.add("タスク")
    todo = todos.complete(1)

    assert todo.done is True


def test_complete_存在しないIDはエラーになる() -> None:
    """存在しないIDを完了にしようとするとKeyErrorになる。"""
    todos = TodoList()
    with pytest.raises(KeyError):
        todos.complete(999)


def test_delete_タスクを削除できる() -> None:
    """deleteでタスクが一覧から消える。"""
    todos = TodoList()
    todos.add("削除するタスク")
    todos.delete(1)

    assert todos.list_all() == []


def test_delete_存在しないIDはエラーになる() -> None:
    """存在しないIDを削除しようとするとKeyErrorになる。"""
    todos = TodoList()
    with pytest.raises(KeyError):
        todos.delete(999)


def test_display_タスクが無い場合() -> None:
    """タスクが無い場合はメッセージを返す。"""
    todos = TodoList()
    assert todos.display() == "タスクはありません。"


def test_display_完了状態がマークで表示される() -> None:
    """displayは完了状態を[x]/[ ]で表示する。"""
    todos = TodoList()
    todos.add("未完了タスク")
    todos.add("完了タスク")
    todos.complete(2)

    expected = "1. [ ] 未完了タスク\n2. [x] 完了タスク"
    assert todos.display() == expected
