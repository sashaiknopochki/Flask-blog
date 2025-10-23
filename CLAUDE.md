# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A simple Flask blog application that uses JSON file storage for blog posts. This is a learning project demonstrating basic CRUD operations with Flask.

## Running the Application

```bash
# Run the development server
python app.py
```

The app runs on `http://0.0.0.0:5001` with debug mode enabled.

## Architecture

**Data Storage**: Blog posts are stored in `data.json` as a JSON array. Each post has:
- `id`: Auto-incrementing integer (generated from max existing ID + 1)
- `author`: String
- `title`: String
- `content`: String

**Data Access Pattern**: All routes directly read/write to `data.json` using file handles. The pattern is:
1. Open file with `r+` mode
2. Load JSON into memory
3. Modify the data structure
4. `f.seek(0)` to reset file pointer
5. `json.dump()` with `indent=2`
6. `f.truncate()` to remove any leftover content

**Known Issue in `/update/<post_id>`**: Line 58 uses array indexing (`blog_posts[post_id-1]`) which assumes post IDs match array positions. This will break if posts are deleted. The POST handler correctly iterates through posts to find matching ID.

## Routes

- `GET /` - Display all blog posts (app.py:8)
- `GET /add` - Show form to add new post (app.py:16)
- `POST /add` - Create new blog post (app.py:16)
- `GET /delete/<int:post_id>` - Delete post and redirect (app.py:38)
- `GET /update/<int:post_id>` - Show pre-filled form to edit post (app.py:52)
- `POST /update/<int:post_id>` - Update existing post (app.py:52)

## Templates

Uses Jinja2 templating with `static/style.css` for styling:
- `templates/index.html` - Main page listing all posts
- `templates/add.html` - Form for creating new posts
- `templates/update.html` - Form for editing posts (currently has incorrect form action pointing to `/add` instead of update route)
