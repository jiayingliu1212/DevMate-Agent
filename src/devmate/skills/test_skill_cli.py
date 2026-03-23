import asyncio

from devmate.skills.recall import semantic_search_skills

async def main():

    print("\n=== 测试 skill 语义搜索 ===")

    results = semantic_search_skills(
        "build fastapi backend service"
    )

    for s in results:
        print("召回 skill:", s["name"])

if __name__ == "__main__":
    asyncio.run(main())