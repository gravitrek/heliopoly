"""
Leads routes - Lead viewing and management
"""
from flask import render_template, request, redirect, url_for, flash, jsonify
from models import Lead, LandingPage, db
from app.utils import require_login, get_user_from_session
from sqlalchemy import desc
from . import leads


@leads.route('/')
@require_login
def index():
    """List user's leads"""
    user = get_user_from_session()

    # Get filters
    page_id = request.args.get('page_id', type=int)
    status = request.args.get('status')
    search = request.args.get('search')

    # Build query
    query = Lead.query.filter_by(user_id=user.id)

    if page_id:
        query = query.filter_by(page_id=page_id)

    if status:
        query = query.filter_by(status=status)

    if search:
        # Search in JSON data (PostgreSQL specific)
        query = query.filter(Lead.data.cast(db.String).like(f'%{search}%'))

    # Order by newest first
    query = query.order_by(desc(Lead.created_at))

    # Paginate
    page_num = request.args.get('page', 1, type=int)
    per_page = 20
    pagination = query.paginate(page=page_num, per_page=per_page, error_out=False)

    # Get user's pages for filter dropdown
    user_pages = LandingPage.query.filter_by(user_id=user.id).all()

    return render_template('leads/index.html',
                         leads=pagination.items,
                         pagination=pagination,
                         pages=user_pages)


@leads.route('/<int:lead_id>')
@require_login
def view(lead_id):
    """View lead details"""
    user = get_user_from_session()
    lead = Lead.query.filter_by(id=lead_id, user_id=user.id).first_or_404()

    # Mark as read
    if not lead.is_read:
        lead.mark_as_read()

    return render_template('leads/view.html', lead=lead)


@leads.route('/<int:lead_id>/star', methods=['POST'])
@require_login
def toggle_star(lead_id):
    """Toggle star status"""
    user = get_user_from_session()
    lead = Lead.query.filter_by(id=lead_id, user_id=user.id).first_or_404()

    lead.toggle_star()

    return jsonify({'success': True, 'is_starred': lead.is_starred})


@leads.route('/<int:lead_id>/status', methods=['POST'])
@require_login
def update_status(lead_id):
    """Update lead status"""
    user = get_user_from_session()
    lead = Lead.query.filter_by(id=lead_id, user_id=user.id).first_or_404()

    status = request.form.get('status')
    if status in ['new', 'contacted', 'qualified', 'converted', 'lost']:
        lead.status = status
        db.session.commit()
        flash('Lead status updated!', 'success')
    else:
        flash('Invalid status', 'error')

    return redirect(url_for('leads.view', lead_id=lead.id))


@leads.route('/<int:lead_id>/notes', methods=['POST'])
@require_login
def update_notes(lead_id):
    """Update lead notes"""
    user = get_user_from_session()
    lead = Lead.query.filter_by(id=lead_id, user_id=user.id).first_or_404()

    lead.notes = request.form.get('notes', '')
    db.session.commit()

    flash('Notes updated!', 'success')
    return redirect(url_for('leads.view', lead_id=lead.id))


@leads.route('/<int:lead_id>/delete', methods=['POST'])
@require_login
def delete(lead_id):
    """Delete lead"""
    user = get_user_from_session()
    lead = Lead.query.filter_by(id=lead_id, user_id=user.id).first_or_404()

    db.session.delete(lead)
    db.session.commit()

    flash('Lead deleted successfully!', 'success')
    return redirect(url_for('leads.index'))


@leads.route('/export')
@require_login
def export():
    """Export leads to CSV"""
    import csv
    from io import StringIO
    from flask import make_response

    user = get_user_from_session()

    # Get filters
    page_id = request.args.get('page_id', type=int)
    status = request.args.get('status')

    # Build query
    query = Lead.query.filter_by(user_id=user.id)

    if page_id:
        query = query.filter_by(page_id=page_id)

    if status:
        query = query.filter_by(status=status)

    query = query.order_by(desc(Lead.created_at))
    all_leads = query.all()

    # Create CSV
    si = StringIO()
    writer = csv.writer(si)

    # Write header
    header = ['ID', 'Page', 'Status', 'Created At']
    if all_leads:
        # Add data fields from first lead
        first_lead_data = all_leads[0].data or {}
        header.extend(first_lead_data.keys())
    writer.writerow(header)

    # Write data
    for lead in all_leads:
        row = [
            lead.id,
            lead.page.title if lead.page else 'N/A',
            lead.status,
            lead.created_at.strftime('%Y-%m-%d %H:%M:%S')
        ]
        # Add data fields
        lead_data = lead.data or {}
        for key in first_lead_data.keys() if all_leads else []:
            row.append(lead_data.get(key, ''))

        writer.writerow(row)

    # Create response
    output = make_response(si.getvalue())
    output.headers["Content-Disposition"] = "attachment; filename=leads_export.csv"
    output.headers["Content-type"] = "text/csv"

    return output
