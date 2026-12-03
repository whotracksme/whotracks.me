&nbsp;

<p align="center">
  <img src="https://raw.githubusercontent.com/ghostery/whotracks.me/master/static/img/who-tracksme-logo.png" width="300px" alt="WhoTracks.Me" />
</p>
<h3 align="center">Bringing Transparency to Online Tracking</h3>

<p align="center">
  <em>
    Transparency
    · Privacy
    · Tracking landscape
    · Built by Ghostery
  </em>
  <br />
  <em>
    <a href="https://www.ghostery.com/whotracksme/trackers" target="_blank" rel="noopener noreferrer">Trackers</a>
    · <a href="https://www.ghostery.com/whotracksme/websites" target="_blank" rel="noopener noreferrer">Websites</a>
    · <a href="https://www.ghostery.com/whotracksme/explorer" target="_blank" rel="noopener noreferrer">Explorer</a>
  </em>
</p>

<p align="center">
  <a href="https://www.ghostery.com" target="_blank" rel="noopener noreferrer">
    <img alt="powered by Ghostery" src="https://img.shields.io/badge/ghostery-powered-blue?logo=ghostery&style=flat-square">
  </a>
  <a href="#license">
    <img alt="License of the source code: MIT" src="https://img.shields.io/badge/source_code-MIT-green?style=flat-square"></a>
  <a href="#license">
    <img alt="License of the WhoTracks.me content and data: CC BY 4.0" src="https://img.shields.io/badge/WhoTracks.me_content_and_data-CC_BY_4.0-green?style=flat-square"></a>
  <a href="#license">
    <img alt="License of the TrackerDB material: CC BY-NC-SA 4.0" src="https://img.shields.io/badge/TrackerDB_material-CC_BY--NC--SA_4.0-orange?style=flat-square"></a>
</p>

# Downloading the data

Each month, we release a new version of the web site. The data from the last month can be directly [accessed through the website](https://www.ghostery.com/whotracksme/explorer).

The raw data, from which the graphs have been computed, is also available as an open data set (updated every month). You can also
download historical data. More information on the raw data can be found [here](whotracksme/data/Readme.md).

WhoTracks.me also builds heavily on another project called [TrackerDB](https://github.com/ghostery/trackerdb),
which is published under the non-commercial [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
license (see [License](#license) below);
all meta data (e.g. company descriptions) is maintained there.

# Using the data

You can directly use the [raw data](whotracksme/data/Readme.md), which are all text files. As an alternative, you an also
download it locally and use the Python API:


```
uv sync --frozen
. .venv/bin/activate
```

The Python API can now be accessed as follows (make sure you have already downloaded data):

```python
from whotracksme.data.loader import DataSource

data = DataSource()

# available entities
data.trackers
data.companies
data.sites
```

A whitepaper for WhoTracks.me is available at https://arxiv.org/abs/1804.08959, and here's a BibTeX entry that you can use to cite it in a publication:

```
@misc{whotracksme,
    title={WhoTracks.Me: Shedding light on the opaque world of online tracking},
    author={Arjaldo Karaj and Sam Macbeth and Rémi Berson and Josep M. Pujol},
    year={2018},
    eprint={1804.08959},
    archivePrefix={arXiv},
    primaryClass={cs.CY}
}
```

# Contributing

We rely on contributions for the community to keep the quality of this project high. If you want, you can support us in multiple ways:
* Do you see inconsistencies in the data? Please open a Github issue [here](https://github.com/whotracksme/whotracks.me/issues). We will have a look!
* Do you see wrong company descriptions? Did we put something in the category? Please check out the [TrackerDB project](https://github.com/ghostery/trackerdb), where all the meta data is kept, and open an [issue](https://github.com/ghostery/trackerdb/issues), or send us a pull request.
* Do you have any feedback on the [WhoTracks.me homepage](https://www.ghostery.com/whotracksme) or about the documentation? Please, let us know, so we can improve.

You can also contact us via email at [info@whotracks.me](mailto:info@whotracks.me)

# Right to Amend

Please read our [Guideline for 3rd parties](https://github.com/ghostery/whotracks.me/blob/master/RIGHT_TO_AMEND.md) wanting to suggest
corrections to their data.

# Local builds

[Readme on local builds](docs/local-build.md) (this is mostly relevant for the maintainer of this project)

# License

- **Source code**: licensed under the [MIT license](LICENSE.md).
- **Content and data of WhoTracks.me itself** (for example, the monthly statistics, the texts and the charts):
  licensed under the [Creative Commons Attribution 4.0 license](https://creativecommons.org/licenses/by/4.0/).
- **TrackerDB material**: licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/),
  the license of its source, [Ghostery TrackerDB](https://github.com/ghostery/trackerdb)
  (Copyright 2017 Ghostery GmbH). The licenses above do not apply to it.
  For commercial use, contact support@ghostery.com. See also [`LICENSE-TRACKERDB.md`](LICENSE-TRACKERDB.md).
  TrackerDB material is:
  - the snapshot [`whotracksme/data/assets/trackerdb.sql`](whotracksme/data/assets/trackerdb.sql),
    an unmodified copy of a TrackerDB release
    (see [`trackerdb.sql.license`](whotracksme/data/assets/trackerdb.sql.license) for the full notice);
  - every copy or export of that snapshot that this project generates, in any format
    (for example, `data/trackerdb.json` in the website build).

The snapshot has been generated from TrackerDB releases since June 2023, and TrackerDB has been
published under CC BY-NC-SA 4.0 from its start. Earlier revisions of the file predate TrackerDB.
The monthly data sets remain under CC BY 4.0; they refer to trackers and organizations by their
TrackerDB identifiers.
