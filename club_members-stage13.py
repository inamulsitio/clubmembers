# === Stage 13: Избранное ===
# Project: ClubMembers
import datetime


class FavoriteManager:
    def __init__(self):
        self._favorites = set()

    def add_favorite(self, member_id):
        self._favorites.add(member_id)

    def remove_favorite(self, member_id):
        self._favorites.discard(member_id)

    def is_favorite(self, member_id):
        return member_id in self._favorites

    def get_favorites(self):
        return sorted(self._favorites)


favorite_manager = FavoriteManager()


def toggle_favorite(member_id):
    if favorite_manager.is_favorite(member_id):
        favorite_manager.remove_favorite(member_id)
        return False
    favorite_manager.add_favorite(member_id)
    return True


def list_favorites():
    return favorite_manager.get_favorites()


def mark_favorite(member):
    favorite_manager.add_favorite(member.id)
    return True


def unmark_favorite(member_id):
    favorite_manager.remove_favorite(member_id)
    return True


def is_member_favorite(member_id):
    return favorite_manager.is_favorite(member_id)


def favorite_count():
    return len(favorite_manager.get_favorites())


def clear_favorites():
    favorite_manager._favorites.clear()
    return True
