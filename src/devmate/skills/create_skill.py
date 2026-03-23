from devmate.skills.manager import create_and_save_skill

path = create_and_save_skill(
    name="create_fastapi_project",
    description="生成最小可运行的 FastAPI 项目，包含 logging、中间件和健康检查接口",
    trigger_hint="当用户要求创建 FastAPI 项目、API 服务、后端脚手架时使用",
    steps=[
        "先调用 project_tree 查看 workspace",
        "创建 pyproject.toml",
        "创建 main.py",
        "创建 logging_config.py",
        "创建 middleware.py",
        "创建 health_check.py",
        "必要时 edit_file 修改主入口",
    ],
    tags=["fastapi", "backend", "scaffold"],
    example_input="生成一个 FastAPI 项目，带 logging、中间件、健康检查接口",
    example_output="创建 main.py、pyproject.toml、logging_config.py、middleware.py、health_check.py",
)

print(path)