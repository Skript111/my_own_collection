# Домашнее задание к занятию 6 «Создание собственных модулей»

**Студент:** Шичков Евгений
**Коллекция:** `my_own_namespace.yandex_cloud_elk` версии `1.0.0`

## Ссылки

- Исходники коллекции: [my_own_namespace/yandex_cloud_elk](./my_own_namespace/yandex_cloud_elk)
- Собранный архив: [my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz](./my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz)
- Модуль: [my_own_module.py](./my_own_namespace/yandex_cloud_elk/plugins/modules/my_own_module.py)
- Роль: [my_own_role](./my_own_namespace/yandex_cloud_elk/roles/my_own_role)

## Что делает модуль

`my_own_namespace.yandex_cloud_elk.my_own_module` создаёт текстовый файл
на удалённом хосте по пути `path` с содержимым `content`.
Поддерживает `check_mode` и идемпотентен: если файл уже существует
с тем же содержимым — возвращает `changed: false`.

## Параметры модуля

| Параметр  | Тип  | Обязательный | Описание                    |
|-----------|------|--------------|-----------------------------|
| `path`    | str  | да           | Путь к создаваемому файлу   |
| `content` | str  | да           | Содержимое файла            |

## Структура коллекции

```
my_own_namespace/yandex_cloud_elk/
├── galaxy.yml
├── plugins/modules/my_own_module.py
└── roles/my_own_role/
    ├── defaults/main.yml
    └── tasks/main.yml
```

Роль `my_own_role` использует переменные `my_own_module_path` и
`my_own_module_content` (обе заданы в `defaults/main.yml`).

## Шаг 4. Локальная проверка модуля

```bash
echo '{"ANSIBLE_MODULE_ARGS": {"path": "/tmp/test_module.txt", "content": "hello from module"}}' | python my_own_module.py
```

Первый запуск — `changed: true`, повторный — `changed: false`.

![Локальная проверка модуля](img/Снимок экрана 2026-12-03 095403.png)

## Шаг 5. Single task playbook

```yaml
- name: Single task playbook
  hosts: localhost
  connection: local
  gather_facts: false
  tasks:
    - name: Create a text file
      my_own_namespace.yandex_cloud_elk.my_own_module:
        path: /tmp/single_task.txt
        content: "Hello from single task playbook\n"
```

## Шаг 6. Проверка идемпотентности

Первый запуск — `changed=1`, второй — `changed=0`.

![Идемпотентность playbook](img/Снимок экрана 2026-12-03 095501.png)

## Шаг 15. Установка коллекции из локального архива

```bash
ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz -p ./collections
```

![Установка коллекции](img/Снимок экрана 2026-12-03 095957.png)

## Шаг 16. Запуск playbook с ролью из установленной коллекции

```bash
ansible-playbook playbook_role.yml
```

![Запуск playbook](img/Снимок экрана 2026-12-03 100043.png)

## Как повторить

```bash
ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz -p ./collections
ansible-playbook playbook_role.yml
```
