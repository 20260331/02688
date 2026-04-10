# 补充核心逻辑单元测试

> **Workspace:** d:\code\trae\20260408-GSB\02688\0408A

---

## User
当前项目的后端测试覆盖率不足，目前只有 test_auth 和 test_attraction，现在需要为其它的核心逻辑都补上单元测试，沿用当前项目中的测试体系，不额外引入其它依赖。

## Assistant
让我先了解项目结构，看看有哪些核心逻辑文件和现有的测试体系：

让我创建一个任务计划并查看需要测试的路由文件：


让我先看看 attraction 路由中是否有推荐相关的接口：


让我查看详细的错误信息来定位问题：


我来修复所有测试问题：



让我继续运行所有测试并修复剩余的问题。

让我查看这些错误的具体信息：


问题出在测试fixture上。`admin_headers` fixture 在每个测试函数上都尝试重新登录，但前一个测试可能已经修改了 admin 用户的状态，导致登录失败。让我检查并修复 fixture：



让我检查 `test_update_user_status_by_admin` 测试做了什么：


我发现问题了！`test_update_user_status_by_admin` 把 admin 用户的状态改成了 `0`（可能是禁用状态），导致后续测试无法用 admin 登录。让我检查 admin.py 里的状态逻辑，然后修正测试确保不修改 admin 自己的状态。


现在我明白了问题所在：`test_update_user_status_by_admin` 按 `created_at` 降序获取用户，而 admin 用户先被 seed，所以排在最前面。测试把 admin 自己的状态改成了 `0`（禁用），导致后续登录失败。

让我修复测试文件：



现在让我运行测试来验证：



所有 **54 个测试全部通过**！

让我再运行一下代码检查和 lint 确保代码质量：


太好了！所有 **54 个测试全部通过**！

**工作完成总结：**

为了提升后端测试覆盖率，我完成了以下工作：

## 新增测试文件

| 测试文件 | 测试用例数量 | 覆盖功能 |
|---------|-------------|---------|
| `tests/test_category.py` | 11 个 | 分类管理 API（CRUD、权限验证、参数校验） |
| `tests/test_collection.py` | 8 个 | 用户收藏功能（登录验证、添加/移除收藏） |
| `tests/test_behavior.py` | 5 个 | 用户行为记录（游客/登录用户、行为类型验证） |
| `tests/test_admin.py` | 10 个 | 管理员功能（用户管理、爬虫状态、统计数据） |
| `tests/test_recommend.py` | 13 个 | 推荐 API + RecommendService 单元测试 |

## Bug 修复

修复了 `tests/test_attraction.py` 中的一个 bug：
- **问题**: `AttributeError: 'WrapperTestResponse' object has no attribute 'raise_for_status'`
- **原因**: Flask 测试客户端响应对象没有 `raise_for_status()` 方法
- **修复**: 改为 `assert list_resp.status_code == 200`

## 测试修复

修复了 `test_admin.py` 的 fixture 问题：
- **问题**: 前一个测试把管理员用户自己的状态设为禁用，导致后续测试登录失败
- **修复**: 更新用户状态时，只筛选 `role=0` 的普通用户，避免修改管理员状态

## 最终结果

✅ **54 个测试全部通过**  
✅ 没有引入新依赖  
✅ 沿用项目现有测试体系  
✅ 测试覆盖：权限验证、CRUD 操作、参数校验、异常场景

