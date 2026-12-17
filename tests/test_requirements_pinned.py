"""
배포되는 Lambda 의존성이 정확한 버전으로 고정되어 있는지 확인한다.

CI가 배포할 때마다 pip이 그날의 최신 버전을 받으면, 코드 한 줄 안 바뀐 함수도
라이브러리가 통째로 바뀐 채 운영에 올라간다(2026-12: SQLAlchemy 2.0 -> 2.1 등).
"""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEPLOYED_REQUIREMENTS = [
    "common_layer/requirements.txt",
    "csv_handler/requirements.txt",
    "email_handler/requirements.txt",
]
PINNED = re.compile(r"^[A-Za-z0-9_.\-\[\]]+==[A-Za-z0-9_.\-+]+$")


class DeployedRequirementsPinnedTest(unittest.TestCase):
    def test_every_deployed_requirement_is_pinned_with_double_equals(self):
        for path in DEPLOYED_REQUIREMENTS:
            with open(os.path.join(ROOT, path)) as f:
                lines = [l.split("#", 1)[0].strip() for l in f]
            for line in filter(None, lines):
                with self.subTest(file=path, requirement=line):
                    self.assertRegex(line, PINNED)


if __name__ == "__main__":
    unittest.main()
