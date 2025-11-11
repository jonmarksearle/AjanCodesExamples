from __future__ import annotations
import asyncio


async def do_io() -> None:
    print("io start")
    await asyncio.sleep(2)
    print("io end")


async def do_other_things() -> None:
    print("doing other things")


def main() -> None:
    loop = asyncio.get_event_loop()
    loop.run_until_complete(do_io())
    loop.run_until_complete(do_other_things())
    loop.close()


if __name__ == "__main__":
    main()
