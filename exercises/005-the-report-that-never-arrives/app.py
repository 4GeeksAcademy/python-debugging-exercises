import asyncio

CAUSE = ""


async def save_report(archive, report):
    await asyncio.sleep(0.05)  # Simulates the wait for a server
    archive.append(report)


async def close_day(archive, guests):
    report = f"{guests} guests"
    save_report(archive, report)
    print("Report saved")


archive = []
asyncio.run(close_day(archive, 42))
print(f"Reports in the archive: {len(archive)}")
