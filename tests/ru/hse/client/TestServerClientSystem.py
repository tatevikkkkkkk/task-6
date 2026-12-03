import os
import re
import time
from pathlib import Path
from shutil import which
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_for_url(process, log_path, timeout=12):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline and process.poll() is None:
        logs = log_path.read_text(encoding="utf-8", errors="replace")
        ready = re.search(r"Listening on http://localhost:(\d+)/", logs)
        if ready:
            return f"http://127.0.0.1:{ready.group(1)}"
        time.sleep(0.1)
    pytest.fail(log_path.read_text(encoding="utf-8", errors="replace"))


@pytest.fixture(scope="module")
def server_url(tmp_path_factory):
    external_url = os.getenv("SERVER_URL")
    if external_url:
        yield external_url
        return

    java = which("java")
    if java is None:
        pytest.fail("Для системных тестов требуется Java 17+ в PATH")

    project_root = Path(__file__).resolve().parents[4]
    jar = project_root / "server" / "HomeTask04Java.jar"
    work_dir = tmp_path_factory.mktemp("java-server")
    log_path = work_dir / "server.log"
    with log_path.open("w", encoding="utf-8") as log:
        process = Popen(
            [java, "-jar", str(jar), "0"],
            cwd=work_dir,
            stdin=PIPE,
            stdout=log,
            stderr=STDOUT,
            text=True,
        )
        try:
            yield _wait_for_url(process, log_path)
        finally:
            try:
                process.communicate("stop\n", timeout=5)
            except TimeoutExpired:
                process.kill()
                process.communicate()


@pytest.fixture
def client(server_url):
    return Client(server_url, None)


class TestServerClientSystem:
    def test_client_register_success(self, client):
        login = f"register_{uuid4().hex}"

        account = client.register(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        client.logout(account)

    def test_client_login_success(self, client):
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        client.logout(account)

        account = client.login(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        client.logout(account)

    def test_client_balance_operations(self, client):
        account = client.register(f"loginBalance_{uuid4().hex}", "somePassword")
        assert account is not None
        try:
            starting_balance = client.get_balance(account)
            assert client.deposit(account, 10.0) == pytest.approx(starting_balance + 10)
            assert client.withdraw(account, 4.0) == pytest.approx(starting_balance + 6)
            assert client.get_balance(account) == pytest.approx(starting_balance + 6)
        finally:
            client.logout(account)
