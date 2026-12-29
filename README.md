Last updated: 2026-12-07

# مكتبة shellsim للغة APL

مكتبة shellsim للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `shellsim`.

## التثبيت

```
عمار مكتبة تحميل shellsim
```

أو من داخل مشروعك:

```apl
استورد shellsim
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `shellsim`، فلازم تكون متسطبة:

```
pip install shellsim
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 25، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `شيلسيم_باكاج_باكاج` | `shellsim.package.Package` | دالة |
| `شيلسيم_باكاج_باكاج_إلى_بايتات` | `shellsim.package.Package.to_bytes` | دالة |
| `شيلسيم_باكاج_باكاج_بويلد_فروم_اضمم` | `shellsim.package.Package.build_from_zip` | دالة |
| `شيلسيم_باكاج_باكاج_بويلد_فروم_ديريكتوري` | `shellsim.package.Package.build_from_directory` | دالة |
| `شيلسيم_باكاج_باكاج_بويلد_فروم_كونتينير` | `shellsim.package.Package.build_from_container` | دالة |
| `شيلسيم_باكاج_باكاج_سبيك` | `shellsim.package.PackageSpec` | دالة |
| `شيلسيم_باكاج_باكاج_فروم_بايتات` | `shellsim.package.Package.from_bytes` | دالة |
| `شيلسيم_باكاج_باكاج_فروم_مسار` | `shellsim.package.Package.from_path` | دالة |
| `شيلسيم_باكاج_باكاج_فروم_ورل` | `shellsim.package.Package.from_url` | دالة |
| `شيلسيم_باكاج_باكاج_ينستانتيات` | `shellsim.package.Package.instantiate` | دالة |
| `شيلسيم_بيبي_باكاج_ينستال_خطأ` | `shellsim.pypi.PackageInstallError` | دالة |
| `شيلسيم_ديسبلي_هوست_ديسبلي_هوست` | `shellsim.display_host.DisplayHost` | دالة |
| `شيلسيم_ديسبلي_هوست_ديسبلي_هوست_إيقاف_ريكويستيد` | `shellsim.display_host.DisplayHost.stop_requested` | دالة |
| `شيلسيم_ديسبلي_هوست_ديسبلي_هوست_بوبليش` | `shellsim.display_host.DisplayHost.publish` | دالة |
| `شيلسيم_ديسبلي_هوست_ديسبلي_هوست_درين_مفاتيح` | `shellsim.display_host.DisplayHost.drain_keys` | دالة |
| `شيلسيم_ديسبلي_هوست_ديسبلي_هوست_مارك_ستوبيد` | `shellsim.display_host.DisplayHost.mark_stopped` | دالة |
| `شيلسيم_كبيثون_C_بيثون_رونتيم` | `shellsim.cpython.CPythonRuntime` | دالة |
| `شيلسيم_كبيثون_C_بيثون_رونتيم_شغّل` | `shellsim.cpython.CPythonRuntime.run` | دالة |
| `شيلسيم_كبيثون_C_بيثون_رونتيم_فروم_ريليس` | `shellsim.cpython.CPythonRuntime.from_release` | دالة |
| `شيلسيم_كبيثون_C_بيثون_رونتيم_فروم_كاتالوج` | `shellsim.cpython.CPythonRuntime.from_catalog` | دالة |
| `شيلسيم_كبيثون_C_بيثون_رونتيم_ماونت` | `shellsim.cpython.CPythonRuntime.mount` | دالة |
| `شيلسيم_كبيثون_C_بيثون_رونتيم_ينستال_بيبي` | `shellsim.cpython.CPythonRuntime.install_pypi` | دالة |
| `شيلسيم_كبيثون_C_بيثون_رونتيم_ينستال_قفل` | `shellsim.cpython.CPythonRuntime.install_lock` | دالة |
| `شيلسيم_كبيثون_C_بيثون_رونتيم_ينستال_وهيل` | `shellsim.cpython.CPythonRuntime.install_wheel` | دالة |
| `شيلسيم_ناتيف_باكاجيس_فيريفي_ريليس_كاتالوج` | `shellsim.native_packages.verify_release_catalog` | دالة |
| `شيلسيم_TYPE_تشيكينج` | `shellsim.TYPE_CHECKING` | ثابت |
| `شيلسيم_افتراضي_PYPI_كاتالوج` | `shellsim.DEFAULT_PYPI_CATALOG` | ثابت |
| `شيلسيم_كبيثون_TYPE_تشيكينج` | `shellsim.cpython.TYPE_CHECKING` | ثابت |
| `شيلسيم_ناتيف_باكاجيس_TYPE_تشيكينج` | `shellsim.native_packages.TYPE_CHECKING` | ثابت |
