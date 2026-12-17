# Catatan Stellar Comp Lab - GitHub Actions

## Tujuan
Catatan cara mengatur CI/CD untuk proyek Stellar Comp Lab.

## Contoh Workflow
```yaml
name: CI
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Setup PHP
        uses: shivammathur/setup-php@v2
        with:
          php-version: '8.2'
      - run: composer install --no-interaction
      - run: vendor/bin/pint --test
      - run: vendor/bin/phpunit
```

## Checklist
- [ ] Workflow sudah ditambahkan.
- [ ] Lint dan test lulus di CI.
- [ ] Dokumentasi diperbarui.

