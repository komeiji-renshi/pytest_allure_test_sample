"""
自定义异常类
"""


class UserManagementError(Exception):
    """用户管理系统基础异常"""
    pass


class UserNotFoundError(UserManagementError):
    """用户不存在异常"""
    pass


class UserAlreadyExistsError(UserManagementError):
    """用户已存在异常"""
    pass


class InvalidUserDataError(UserManagementError):
    """无效用户数据异常"""
    pass


class AuthenticationError(UserManagementError):
    """认证失败异常"""
    pass


class PermissionError(UserManagementError):
    """权限不足异常"""
    pass
