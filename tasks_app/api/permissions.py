from rest_framework.permissions import BasePermission


class IsTaskBoardOwnerOrMember(BasePermission):
    def has_object_permission(self, request, view, obj):
        board = obj.board
        is_owner = board.owner == request.user
        is_member = request.user in board.members.all()
        return is_owner or is_member


class IsTaskCreatorOrBoardOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        is_creator = obj.created_by == request.user
        is_board_owner = obj.board.owner == request.user
        return is_creator or is_board_owner