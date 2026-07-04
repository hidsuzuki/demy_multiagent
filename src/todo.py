"""TODOリストを管理するモジュール。

タスクの追加・一覧表示・完了マーク・削除の機能を提供する。
"""

from dataclasses import dataclass

CATEGORIES: tuple[str, ...] = ("仕事", "プライベート", "その他")
"""指定可能なカテゴリの一覧。"""

DEFAULT_CATEGORY: str = "その他"
"""カテゴリを省略した場合に使われるデフォルト値。"""


@dataclass
class Todo:
    """1件のTODOタスクを表すデータクラス。

    Attributes:
        id: タスクを一意に識別するID
        title: タスクの内容
        done: 完了済みかどうか
        category: タスクのカテゴリ（仕事・プライベート・その他）
    """

    id: int
    title: str
    done: bool = False
    category: str = DEFAULT_CATEGORY


class TodoList:
    """複数のTODOタスクを管理するクラス。

    タスクの追加、一覧取得・表示、完了マーク、削除の操作を提供する。
    """

    def __init__(self) -> None:
        """空のTODOリストを初期化する。"""
        self._todos: list[Todo] = []
        self._next_id: int = 1

    def add(self, title: str, category: str = DEFAULT_CATEGORY) -> Todo:
        """タスクを追加する。

        Args:
            title: 追加するタスクの内容
            category: タスクのカテゴリ。省略した場合は「その他」になる

        Returns:
            追加されたTodoオブジェクト

        Raises:
            ValueError: titleが空文字または空白のみの場合
            ValueError: categoryがCATEGORIESに含まれない場合
        """
        if not title or not title.strip():
            raise ValueError("タスクの内容を指定してください。")
        if category not in CATEGORIES:
            raise ValueError(f"カテゴリは{CATEGORIES}のいずれかを指定してください。")

        todo = Todo(id=self._next_id, title=title.strip(), category=category)
        self._todos.append(todo)
        self._next_id += 1
        return todo

    def list_all(self) -> list[Todo]:
        """すべてのタスクを取得する。

        Returns:
            登録されているTodoオブジェクトのリスト（追加順）
        """
        return list(self._todos)

    def display(self) -> str:
        """タスク一覧を表示用の文字列に整形して返す。

        Returns:
            各タスクを1行ずつ整形した文字列。タスクが無い場合は
            その旨のメッセージを返す。
        """
        if not self._todos:
            return "タスクはありません。"

        return "\n".join(self._format_line(todo) for todo in self._todos)

    def __str__(self) -> str:
        """TodoListの中身を文字列で返す。

        完了済みのタスクには末尾に✓マークを付ける。

        Returns:
            各タスクを1行ずつ整形した文字列。タスクが無い場合は
            その旨のメッセージを返す。
        """
        if not self._todos:
            return "タスクはありません。"

        lines: list[str] = []
        for todo in self._todos:
            checkmark = " ✓" if todo.done else ""
            lines.append(f"{self._format_line(todo)}{checkmark}")
        return "\n".join(lines)

    @staticmethod
    def _format_line(todo: Todo) -> str:
        """1件のタスクを表示用の1行に整形する。

        Args:
            todo: 整形対象のTodoオブジェクト

        Returns:
            整形済みの1行文字列
        """
        mark = "[x]" if todo.done else "[ ]"
        return f"{todo.id}. {mark} {todo.title} [{todo.category}]"

    def complete(self, todo_id: int) -> Todo:
        """指定したタスクを完了済みにマークする。

        Args:
            todo_id: 完了にするタスクのID

        Returns:
            完了済みにしたTodoオブジェクト

        Raises:
            KeyError: 指定したIDのタスクが存在しない場合
        """
        todo = self._find(todo_id)
        todo.done = True
        return todo

    def delete(self, todo_id: int) -> Todo:
        """指定したタスクを削除する。

        Args:
            todo_id: 削除するタスクのID

        Returns:
            削除されたTodoオブジェクト

        Raises:
            KeyError: 指定したIDのタスクが存在しない場合
        """
        todo = self._find(todo_id)
        self._todos.remove(todo)
        return todo

    def _find(self, todo_id: int) -> Todo:
        """IDでタスクを検索する内部メソッド。

        Args:
            todo_id: 検索するタスクのID

        Returns:
            見つかったTodoオブジェクト

        Raises:
            KeyError: 指定したIDのタスクが存在しない場合
        """
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        raise KeyError(f"ID {todo_id} のタスクは存在しません。")
