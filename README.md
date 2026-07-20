<a id="readme-top"></a>

[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]

<br />
<div align="center">

  <h3 align="center">Database Performance Comparison</h3>

  <p align="center">
    Python benchmark project comparing MySQL and MongoDB performance on the same sales transaction workload with logs, charts, and a report.
    <br />
    <a href="docs/GITHUB_DESCRIPTION.md"><strong>Explore the docs</strong></a>
    <br />
    <br />
    <a href="#usage">View Usage</a>
    &middot;
    <a href="https://github.com/ahmed3bahaa/DB-Performance-Comparison/issues/new">Report Bug</a>
    &middot;
    <a href="https://github.com/ahmed3bahaa/DB-Performance-Comparison/issues/new">Request Feature</a>
  </p>
</div>

<details>
  <summary>Table of Contents</summary>
  <ol>
    <li><a href="#about-the-project">About The Project</a><ul><li><a href="#built-with">Built With</a></li></ul></li>
    <li><a href="#getting-started">Getting Started</a><ul><li><a href="#prerequisites">Prerequisites</a></li><li><a href="#installation">Installation</a></li></ul></li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#how-it-works">How It Works</a></li>
    <li><a href="#project-structure">Project Structure</a></li>
    <li><a href="#validation">Validation</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>

## About The Project


Python benchmark project comparing MySQL and MongoDB performance on the same sales transaction workload with logs, charts, and a report.

The repository currently offers:

- Bulk insert benchmarks at 10K, 100K, and 1M rows
- Single-record lookup and date range query tests
- Aggregation, update, delete, indexed, and non-indexed comparisons
- MySQL JOIN vs MongoDB lookup test
- CPU and RAM usage measurement
- Generated CSV logs and chart PNG outputs


<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Built With

- Python
- MySQL
- MongoDB
- Pandas
- Matplotlib
- SQLAlchemy

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Getting Started

Follow these steps to clone the repository and run the project locally.

### Prerequisites

- Python 3.10+
- MySQL Server
- MongoDB Server
- Sales dataset at veri_seti/sales_dataset.csv

### Installation

~~~bash
git clone https://github.com/ahmed3bahaa/DB-Performance-Comparison.git
cd DB-Performance-Comparison
cp .env.example .env
pip install -r requirements.txt
~~~

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Usage

Useful commands and entry points:

~~~bash
python Kaynak_Kodlar/Main.py
~~~

~~~bash
python Kaynak_Kodlar/insert.py
~~~

~~~bash
python Kaynak_Kodlar/CRUD_Operations.py
~~~

~~~bash
python Kaynak_Kodlar/Join.py
~~~

~~~bash
python Kaynak_Kodlar/Grafik_Olusturucu.py
~~~

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## How It Works

```text
Sales CSV dataset -> cleaning script -> MySQL and MongoDB loads -> benchmark operations -> CSV logs -> generated charts
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Project Structure

- Kaynak_Kodlar/ - benchmark, cleaning, CRUD, join, chart, and config scripts
- Sonuclar_ve_Loglar/ - included benchmark CSV and charts
- doc/ - report PDF
- docs/ - project explanation and GitHub deployment notes
- .env.example - database connection template

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Validation

Run the most relevant checks for this repository:

~~~bash
python -m py_compile Kaynak_Kodlar/*.py
~~~

Live checks need the matching local services, datasets, credentials, or lab tools installed first.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Roadmap

- Add a short dataset setup guide so the benchmark can be repeated from a clean machine.
- Keep the generated charts and CSV logs tied to the script that created them.
- Add one command that runs the full benchmark sequence in the intended order.
- Document hardware, database versions, and index settings beside future benchmark results.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Contributing

Contributions are welcome for documentation, examples, tests, and implementation improvements.

1. Fork the project.
2. Create your feature branch:

   ~~~bash
   git checkout -b feature/AmazingFeature
   ~~~

3. Commit your changes:

   ~~~bash
   git commit -m "Add some AmazingFeature"
   ~~~

4. Push to the branch:

   ~~~bash
   git push origin feature/AmazingFeature
   ~~~

5. Open a pull request.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Top Contributors

<a href="https://github.com/ahmed3bahaa/DB-Performance-Comparison/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=ahmed3bahaa/DB-Performance-Comparison" alt="Top contributors for Database Performance Comparison" />
</a>

## License

This repository does not include a root license yet. Add one before reusing or distributing the project outside its original coursework, lab, or prototype context.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Contact

Project owner: [@ahmed3bahaa](https://github.com/ahmed3bahaa)

Project Link: [https://github.com/ahmed3bahaa/DB-Performance-Comparison](https://github.com/ahmed3bahaa/DB-Performance-Comparison)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Acknowledgments

- README structure adapted from [ahmed3bahaa/readme-template](https://github.com/ahmed3bahaa/readme-template).
- Project files, reports, fixtures, and documentation included in this repository.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

[contributors-shield]: https://img.shields.io/github/contributors/ahmed3bahaa/DB-Performance-Comparison.svg?style=for-the-badge
[contributors-url]: https://github.com/ahmed3bahaa/DB-Performance-Comparison/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/ahmed3bahaa/DB-Performance-Comparison.svg?style=for-the-badge
[forks-url]: https://github.com/ahmed3bahaa/DB-Performance-Comparison/network/members
[stars-shield]: https://img.shields.io/github/stars/ahmed3bahaa/DB-Performance-Comparison.svg?style=for-the-badge
[stars-url]: https://github.com/ahmed3bahaa/DB-Performance-Comparison/stargazers
[issues-shield]: https://img.shields.io/github/issues/ahmed3bahaa/DB-Performance-Comparison.svg?style=for-the-badge
[issues-url]: https://github.com/ahmed3bahaa/DB-Performance-Comparison/issues
