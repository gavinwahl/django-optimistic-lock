CHANGES
=======

2.0.2 (unreleased)
------------------

- Nothing changed yet.


2.0.1 (2026-12-03)
------------------

- A save that raises ``ConcurrentUpdate`` leaves the instance's version
  unchanged. Before, the failed save incremented it. Saving the same instance
  again could then succeed and overwrite the changes it had conflicted with.
  (#12)


2.0.0 (2026-12-01)
------------------

- Django 6.0 support: ``VersionedMixin._do_update`` accepts and passes through
  the new ``returning_fields`` argument.
- Drop support for Django older than 4.2 and Python older than 3.8.


1.0.0 (2019-01-02)
------------------
- Django 1.11 support

0.1.0 (2016-12-01)
------------------
- First release
